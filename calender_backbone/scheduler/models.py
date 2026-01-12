from django.db import models

class Task(models.Model):
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    title = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} ({self.start_time}-{self.end_time})"
