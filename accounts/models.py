from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver   # REQUIRED

# ------------------------------
# 1️⃣ Profile Model
# ------------------------------
class Profile(models.Model):
    ROLE_CHOICES = [
        ('EMPLOYEE', 'Employee'),
        ('MANAGER', 'Manager'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='EMPLOYEE')

    def __str__(self):
        return f"{self.user.username} - {self.role}"


# ------------------------------
# 2️⃣ Auto-create Leave Balance for New User
# ------------------------------
@receiver(post_save, sender=Profile)
def create_leave_balance_on_profile(sender, instance, created, **kwargs):
    """Auto-create leave balances when a Profile is created."""
    if created:
        from leaves.models import LeaveType, LeaveBalance  # import inside function

        default_days = {
            "CL": 12,
            "SL": 10,
            "EL": 15,
        }

        for code, total in default_days.items():
            try:
                lt = LeaveType.objects.get(code=code)

                LeaveBalance.objects.get_or_create(
                    user=instance.user,
                    leave_type=lt,
                    defaults={"total_days": total, "used_days": 0}
                )

            except LeaveType.DoesNotExist:
                continue
