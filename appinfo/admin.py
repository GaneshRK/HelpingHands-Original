from django.contrib import admin
from .models import AppInfo, AppScreenshot

class AppScreenshotInline(admin.TabularInline):
    model = AppScreenshot
    extra = 5  # number of upload slots


@admin.register(AppInfo)
class AppInfoAdmin(admin.ModelAdmin):
    inlines = [AppScreenshotInline]