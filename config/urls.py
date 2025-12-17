from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/chat/', views.chat, name='chat'),
    path('api/chat/history/', views.chat_history, name='chat_history'),
]