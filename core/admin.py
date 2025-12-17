from django.contrib import admin
from .models import ChatMessage

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'message', 'created_at']
    list_filter = ['created_at']
    search_fields = ['session_id', 'message', 'response']
    readonly_fields = ['created_at']