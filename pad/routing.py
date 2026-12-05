from django.urls import re_path

from . import consumers

websocket_urlpatterns = [
    re_path(r"ws/pad/$", consumers.PadConsumer.as_asgi()),
]