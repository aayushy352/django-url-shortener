from django.urls import path
from .views import dashboard, create_short_url, delete_url, redirect_url

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('create/', create_short_url, name='create'),
    path('delete/<int:id>/', delete_url, name='delete'),
    path('<str:short_code>/', redirect_url, name='redirect'),
]
