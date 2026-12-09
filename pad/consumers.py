import threading
import json
import vgamepad as vg
from channels.generic.websocket import WebsocketConsumer

class PadConsumer(WebsocketConsumer):

    def connect(self):
        self.timer=None
        self.gamepad = vg.VX360Gamepad()
        self.accept()
        print("connected")
        self.send(text_data="Connected to PadConsumer")

    def on_timeout(self):
        if hasattr(self,"gamepad"):
            print("timeout: client silent, resetting")
            self.gamepad.reset()
            self.gamepad.update()
    
    def receive(self, text_data=None, bytes_data=None):
        if text_data is None:
            return

        try:
            data = json.loads(text_data)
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

        # Gas = right trigger and Brake = left trigger
        self.gamepad.right_trigger(value=255 if w else 0)
        self.gamepad.left_trigger(value=255 if s else 0)

        # Steering: A and D together cancel out to centre
        if a and not d:
            x = -32768
        elif d and not a:
            x = 32767
        else:
            x = 0
        self.gamepad.left_joystick(x_value=x, y_value=0)

        # Nothing reaches the game until update()
        self.gamepad.update()
        print("w:", w, "a:", a, "s:", s, "d:", d)
        
        if self.timer is not None:
            self.timer.cancel()
        self.timer = threading.Timer(0.5, self.on_timeout)
        self.timer.daemon = True
        self.timer.start()

    def disconnect(self, close_code):
        if self.timer is not None:
            self.timer.cancel()
        # Release everything so the car can't keep accelerating
        if hasattr(self, "gamepad"):
            self.gamepad.reset()
            self.gamepad.update()
            del self.gamepad
        print("disconnected:", close_code)
