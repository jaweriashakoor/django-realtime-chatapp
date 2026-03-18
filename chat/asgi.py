"""
ASGI config for chat project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter

# Import your routing and the new middleware we are about to create
from chatapp.routing import websocket_urlpatterns
from chatapp.middleware import JWTAuthMiddleware 

# Ensure this matches your project folder name (the one containing settings.py)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": JWTAuthMiddleware( 
        URLRouter(
            websocket_urlpatterns
        )
    ),
})
