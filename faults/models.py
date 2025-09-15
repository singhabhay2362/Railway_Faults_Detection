from django.db import models
from django.contrib.auth.models import User


class FaultRecord(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("assigned", "Assigned"),
        ("resolved", "Resolved"),
    ]

    # Save all images directly inside MEDIA_ROOT (fault_images/)
    image = models.ImageField(upload_to="", blank=True, null=True)

    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    # For self-training and notifications
    confirmed = models.BooleanField(default=False)   # True: fault, False: not fault
    sent_to_service = models.BooleanField(default=False)  # Alert sent via WhatsApp/Email

    def __str__(self):
        return f"Fault #{self.id} - {self.status}"


class TaskStatus(models.Model):
    task_id = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    result = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']  # Latest first

    def __str__(self):
        return f"{self.name} ({self.status})"
