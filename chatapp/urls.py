from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # Auth
    path('auth/register/', views.RegisterView.as_view()),
    path('auth/login/',    TokenObtainPairView.as_view()),
    path('auth/refresh/',  TokenRefreshView.as_view()),

    # Conversations
    path('conversations/',           views.ConversationListCreateView.as_view()),

    # Messages
    path('conversations/<int:convo_id>/messages/', views.MessageListCreateView.as_view()),
]