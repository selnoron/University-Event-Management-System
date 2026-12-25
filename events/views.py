from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Event, Registration


@transaction.atomic
def reserve(event_id, student_id, cancel=False):
    # Lock the parent even when no registration rows exist yet.
    event = get_object_or_404(Event.objects.select_for_update(), pk=event_id)
    if event.starts <= timezone.now():
        return "Closed"
    seats = event.registration_set
    mine = seats.filter(student_id=student_id)
    if cancel:
        mine.delete()
        return "Cancelled"
    if mine.exists():
        return "Already registered"
    if seats.count() >= event.capacity:
        return "Full"
    Registration.objects.create(event=event, student_id=student_id)
    return "Registered"


@login_required
@require_POST
def change(request, pk):
    result = reserve(pk, request.user.pk, request.POST.get("action") == "cancel")
    messages.info(request, result)
    return redirect("home")


@login_required
def home(request):
    events = Event.objects.filter(starts__gt=timezone.now()).select_related("club").order_by("starts")
    query = request.GET.get("q", "")
    joined = request.user.registration_set.values_list("event_id", flat=True)
    return render(request, "home.html", {"events": events.filter(title__icontains=query),
                                          "joined": list(joined), "q": query})


@login_required
def roster(request, pk):
    event = get_object_or_404(Event, pk=pk, club__owner=request.user)
    return render(request, "roster.html", {"event": event})
