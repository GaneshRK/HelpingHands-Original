from django.db import models 

class Member(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='members/')
    linkedin = models.URLField(blank=True)
    instagram = models.URLField(blank=True)