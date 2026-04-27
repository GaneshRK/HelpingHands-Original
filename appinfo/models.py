from django.db import models

class AppInfo(models.Model):
    name = models.CharField(max_length=100)
    description1 = models.TextField()
    description2 = models.TextField()

    def __str__(self):
        return self.name


# 🔥 MULTIPLE SCREENSHOTS MODEL
class AppScreenshot(models.Model):
    app = models.ForeignKey(AppInfo, on_delete=models.CASCADE, related_name='screenshots')
    image = models.ImageField(upload_to='app/screenshots/')

    def __str__(self):
        return f"{self.app.name} Screenshot"