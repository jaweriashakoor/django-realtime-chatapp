from channels.db import database_sync_to_async
from django.contrib.auth.models import AnonymousUser
from rest_framework_simplejwt.tokens import AccessToken
from django.contrib.auth import get_user_model

User = get_user_model()

@database_sync_to_async
def get_user(user_id):
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        return AnonymousUser()

class JWTAuthMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        # Look for the 'authorization' header in the WebSocket handshake
        headers = dict(scope['headers'])
        if b'authorization' in headers:
            try:
                # Extract 'Bearer <token>'
                token_name, token_key = headers[b'authorization'].decode().split()
                if token_name == 'Bearer':
                    decode_token = AccessToken(token_key)
                    user_id = decode_token['user_id']
                    scope['user'] = await get_user(user_id)
            except Exception:
                scope['user'] = AnonymousUser()
        else:
            scope['user'] = AnonymousUser()

        return await self.app(scope, receive, send)