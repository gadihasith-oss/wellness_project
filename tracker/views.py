from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg
from .models import JournalEntry
import json


def home_view(request):
    return render(request, 'home.html')


def register_view(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'login.html')


@login_required
def dashboard_view(request):
    entries = JournalEntry.objects.filter(user=request.user)

    context = {
        "total_entries": entries.count(),
        "avg_mood": entries.aggregate(Avg('mood'))['mood__avg'] or 0,
        "avg_sleep": entries.aggregate(Avg('sleep_hours'))['sleep_hours__avg'] or 0,
    }

    return render(request, 'dashboard.html', context)


@login_required
def journal_view(request):
    if request.method == "POST":
        JournalEntry.objects.create(
            user=request.user,
            mood=request.POST.get('mood'),
            sleep_hours=request.POST.get('sleep'),
            stress_level=request.POST.get('stress'),
            gratitude_note=request.POST.get('gratitude'),
            notes=request.POST.get('notes')
        )
        return redirect('dashboard')

    return render(request, 'journal.html')


from django.db.models import Avg
import json

@login_required
def analytics_view(request):
    entries = JournalEntry.objects.filter(user=request.user)

    avg_mood = entries.aggregate(Avg('mood'))['mood__avg'] or 0
    avg_sleep = entries.aggregate(Avg('sleep_hours'))['sleep_hours__avg'] or 0

    # Smart Suggestion Logic
    if entries.count() == 0:
        suggestion = "Start adding journal entries to see insights 😊"

    elif avg_sleep < 6:
        suggestion = "⚠️ Your sleep is low. Try getting at least 7 hours daily."

    elif avg_mood < 3:
        suggestion = "💛 Your mood seems low. Consider relaxation or meditation."

    else:
        suggestion = "🔥 Great job! You're maintaining good wellness habits."

    # Mood counts for pie chart
    mood_counts = [
        entries.filter(mood=1).count(),
        entries.filter(mood=2).count(),
        entries.filter(mood=3).count(),
        entries.filter(mood=4).count(),
        entries.filter(mood=5).count(),
    ]

    context = {
        "suggestion": suggestion,
        "mood_counts": json.dumps(mood_counts),
    }

    return render(request, "analytics.html", context)
