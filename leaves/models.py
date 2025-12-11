from django.db import models
from django.contrib.auth.models import User

class LeaveType(models.Model):
    code = models.CharField(max_length=5, unique=True)
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class LeaveBalance(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)
    total_days = models.IntegerField(default=0)
    used_days = models.IntegerField(default=0)

    @property
    def remaining(self):
        return self.total_days - self.used_days

    def __str__(self):
        return f"{self.user.username} - {self.leave_type.code}"

class Leave(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('CANCELLED', 'Cancelled'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    applied_on = models.DateTimeField(auto_now_add=True)
    manager_comment = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.leave_type.code} ({self.status})"
