from django.shortcuts import render
from .models import AppInfo
from members.models import Member

def app_page(request):
    app = AppInfo.objects.first()
    members = Member.objects.all()

    return render(request, 'appinfo/app.html', {
        'app': app,
        'members': members
    })