from channels.generic.websocket import WebsocketConsumer

class PadConsumer(WebsocketConsumer):

    def connect(self):
        self.accept()
        print("connected")
        self.send(text_data="Connected to PadConsumer")

    def receive(self, text_data=None, bytes_data=None):
        print("received:", text_data)
        self.send(text_data=text_data)

    def disconnect(self, close_code):
        print("disconneted:", close_code)
