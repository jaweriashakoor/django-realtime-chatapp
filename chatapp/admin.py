from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Conversation, Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    # Matches the 'timestamp' field in your Message model
    list_display = ('sender', 'conversation', 'content', 'timestamp', 'is_read')
    list_filter = ('timestamp', 'is_read', 'conversation')
    search_fields = ('content', 'sender__username')

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    # Matches the 'created_at' field in your Conversation model
    list_display = ('id', 'created_at')