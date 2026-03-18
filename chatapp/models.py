from django.db import models
from django.contrib.auth.models import User

class Conversation(models.Model):
    participants = models.ManyToManyField(User, related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Shows which users are in the conversation in the Admin list
        usernames = ", ".join([u.username for u in self.participants.all()])
        return f"Chat {self.id}: {usernames}"

class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation, on_delete=models.CASCADE, related_name='messages'
    )
    sender = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        # SAFE CHECK: If sender is None, show 'System/Anonymous' instead of crashing
        sender_display = self.sender.username if self.sender else "System/Anonymous"
        return f"{sender_display}: {self.content[:40]}"