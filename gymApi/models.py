from django.db import models

class GymMembership(models.Model):
    MEMBERSHIP_CHOICES = [
        ('personal_trainer', 'Personal Trainer'),
        ('without_personal_trainer', 'Without Personal Trainer'),
        ('cardio', 'Cardio'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership_type = models.CharField(
        max_length=30,
        choices=MEMBERSHIP_CHOICES,
        default='without_personal_trainer',
    )

    def __str__(self):
        return f"{self.name} ({self.get_membership_type_display()})"