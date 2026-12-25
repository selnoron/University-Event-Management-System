from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from datetime import timedelta
from django.db import connections, IntegrityError, transaction
from django.test import TransactionTestCase, Client
from django.utils import timezone
from .models import User, Club, Event, Registration
from .views import reserve


class Workflow(TransactionTestCase):
    def setUp(self):
        self.users = [User.objects.create(username=str(i)) for i in range(5)]
        self.club = Club.objects.create(owner=self.users[0], name="Lab")
        self.event = self.make_event()
        self.url = f"/events/{self.event.pk}/"

    def make_event(self):
        return Event.objects.create(title="Photo", club=self.club, capacity=2,
                                    starts=timezone.now()+timedelta(days=1))

    def test_login_search_cancel(self):
        u = self.users[1]
        u.set_password("sample")
        u.save()
        self.assertEqual(self.client.get("/").status_code, 302)
        self.assertContains(self.client.get("/login/"), "Sign in")
        self.assertEqual(self.client.post("/login/", {"username":u.username,"password":"sample"}).status_code,302)
        self.assertContains(self.client.get("/?q=phot"), "Photo")
        self.assertNotContains(self.client.get("/?q=music"), "Photo")
        self.assertContains(self.client.post(self.url, follow=True), "Registered")
        self.assertContains(self.client.post(self.url, follow=True), "Already registered")
        self.assertEqual(Registration.objects.count(), 1)
        self.client.post(self.url, {"action":"cancel"})
        self.assertFalse(Registration.objects.exists())

    def test_access(self):
        c = Client(enforce_csrf_checks=True)
        c.force_login(self.users[1])
        self.assertEqual(c.post(self.url).status_code, 403)
        self.assertEqual(c.get(self.url).status_code, 405)
        self.assertEqual(c.get(self.url+"roster/").status_code, 404)
        reserve(self.event.pk, self.users[1].pk)
        c.force_login(self.users[0])
        self.assertContains(c.get(self.url+"roster/"), "<p>1</p>")

    def test_unique(self):
        for _ in range(2):
            reserve(self.event.pk, self.users[1].pk)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Registration.objects.create(event=self.event, student=self.users[1])

    def test_last_seat(self):
        def enter(uid):
            try:
                gate.wait(timeout=10)
                return reserve(event.pk, uid)
            finally:
                connections.close_all()

        with ThreadPoolExecutor(4) as pool:
            for i in range(10):
                event = self.make_event()
                first = self.users[0].pk
                reserve(event.pk, first)
                gate = Barrier(4)
                results = list(pool.map(enter, [u.pk for u in self.users[1:]]))
                ids = list(event.registration_set.values_list("student_id", flat=True))
                print("Round", i+1, sorted(results), "persisted", len(ids))
                self.assertCountEqual(results, ["Registered"] + ["Full"]*3)
                self.assertIn(first, ids)
                self.assertEqual(len(set(ids)), 2)
                self.assertEqual(len(ids), 2)
