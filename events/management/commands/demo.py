from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from events.models import Club, Event, User


class Command(BaseCommand):
    help = "Seed a fresh local demo only"

    def handle(self, **options):
        if User.objects.exists():
            self.stdout.write("Existing users found. No changes.")
            return
        owner = User.objects.create_user("organizer", password="local-demo")
        for name in ("student", "student2"):
            User.objects.create_user(name, password="local-demo")
        club = Club.objects.create(owner=owner, name="Creative Lab")
        for i, title in enumerate(("Campus photo walk", "Design critique", "Poster workshop"), 1):
            Event.objects.create(club=club, title=title, capacity=i,
                                 starts=timezone.now()+timedelta(days=i))
