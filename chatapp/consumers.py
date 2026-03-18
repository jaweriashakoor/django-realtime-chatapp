import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Conversation, Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # The convo_id comes from your URL (e.g., /ws/chat/1/)
        self.convo_id = self.scope['url_route']['kwargs']['convo_id']
        self.room_group_name = f'chat_{self.convo_id}'

        # Join the room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_content = data.get('message')
        
        # In a real app, 'self.scope["user"]' would be the logged-in user
        user = self.scope['user'] 

        # Save to database
        if message_content:
            await self.save_message(user, message_content)

            # Broadcast to everyone in the room
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'chat_message',
                    'message': message_content,
                    'sender': user.username if user.is_authenticated else "Anonymous"
                }
            )

    async def chat_message(self, event):
        # Send the broadcasted message back to the browser
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'sender': event['sender']
        }))

    @database_sync_to_async
    def save_message(self, user, content):
        # Look up the conversation object first
        try:
            convo = Conversation.objects.get(id=self.convo_id)
            # Create the message linked to that conversation
            return Message.objects.create(
                conversation=convo,
                sender=user if user.is_authenticated else None, # Handles guests for now
                content=content
            )
        except Conversation.DoesNotExist:
            print(f"Error: Conversation {self.convo_id} does not exist.")