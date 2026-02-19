from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class JournalEntry(models.Model):
    MOOD_CHOICES = [
        (1, "Very Sad"),
        (2, "Sad"),
        (3, "Neutral"),
        (4, "Happy"),
        (5, "Very Happy"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.IntegerField(choices=MOOD_CHOICES)
    sleep_hours = models.FloatField()
    stress_level = models.IntegerField(default=3)
    gratitude_note = models.TextField(blank=True)
    notes = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.created_at.date()}"
