from django.db import models

class QuizResponse(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    score = models.IntegerField()
    feedback = models.TextField()

    def __str__(self):
        return self.name
