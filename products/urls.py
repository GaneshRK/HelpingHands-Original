from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_page, name='product_page'),  # ✅ no ID needed
]