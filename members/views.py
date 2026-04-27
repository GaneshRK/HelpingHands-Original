from django.shortcuts import render, get_object_or_404
from .models import Member

def member_detail(request, id):
    member = get_object_or_404(Member, id=id)
    return render(request, 'members/member_detail.html', {
        'member': member
    })