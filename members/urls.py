from django.urls import path
from . import views

app_name = 'members'

urlpatterns = [
    path('<int:id>/', views.member_detail, name='member_detail'),
]