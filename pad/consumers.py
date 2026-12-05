import json
from channels.generic.websocket import WebsocketConsumer

class PadConsumer(WebsocketConsumer):

    def connect(self):
        self.accept()
        print("connected")
        self.send(text_data="Connected to PadConsumer")

    def receive(self, text_data=None, bytes_data=None):
        if text_data == None:
            return

        try:
            data=json.loads(text_data)
        except json.JSONDecodeError:
            print("bad JSON:", text_data)
            return
        
        if not isinstance(data, dict):
            print("not an object:", data)
            return

        # Read each key safely: missing means not pressed
        w = bool(data.get("w", False))
        a = bool(data.get("a", False))
        s = bool(data.get("s", False))
        d = bool(data.get("d", False))

        print("w:", w, "a:", a, "s:", s, "d:", d)

    def disconnect(self, close_code):
        print("disconneted:", close_code)
