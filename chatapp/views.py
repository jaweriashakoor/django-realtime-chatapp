from django.shortcuts import render

# Create your views here.
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from .models import Conversation, Message
from .serializers import (
    RegisterSerializer, ConversationSerializer, MessageSerializer
)

# --- Auth ---

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


# --- Conversations ---

class ConversationListCreateView(APIView):
    """List all conversations for logged-in user, or start a new one."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        convos = request.user.conversations.all()
        serializer = ConversationSerializer(convos, many=True)
        return Response(serializer.data)

    def post(self, request):
        participant_id = request.data.get('participant_id')
        if not participant_id:
            return Response({'error': 'participant_id required'}, status=400)

        try:
            other_user = User.objects.get(id=participant_id)
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=404)

        # Reuse existing conversation between the two users if it exists
        existing = Conversation.objects.filter(
            participants=request.user
        ).filter(
            participants=other_user
        ).first()

        if existing:
            return Response(ConversationSerializer(existing).data)

        convo = Conversation.objects.create()
        convo.participants.add(request.user, other_user)
        return Response(ConversationSerializer(convo).data, status=201)


# --- Messages ---

class MessageListCreateView(APIView):
    """Get all messages in a conversation, or send a new one."""
    permission_classes = [IsAuthenticated]

    def get_conversation(self, convo_id, user):
        try:
            return user.conversations.get(id=convo_id)
        except Conversation.DoesNotExist:
            return None

    def get(self, request, convo_id):
        convo = self.get_conversation(convo_id, request.user)
        if not convo:
            return Response({'error': 'Conversation not found'}, status=404)

        # Mark messages as read
        convo.messages.exclude(sender=request.user).update(is_read=True)

        messages = convo.messages.all()
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)

    def post(self, request, convo_id):
        convo = self.get_conversation(convo_id, request.user)
        if not convo:
            return Response({'error': 'Conversation not found'}, status=404)

        serializer = MessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(sender=request.user, conversation=convo)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
