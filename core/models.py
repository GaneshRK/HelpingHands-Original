from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=150)
    subject = models.CharField(max_length=200)
    email = models.EmailField()
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject