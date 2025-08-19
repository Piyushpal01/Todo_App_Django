from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=50, null=False, blank=False)
    category = models.CharField(max_length=20, null=False, blank=False)
    description = models.TextField(max_length=250, null=False, blank=False)
    date_added = models.DateField(auto_now=True)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.title} - {self.date_added}"
