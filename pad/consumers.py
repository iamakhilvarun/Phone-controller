import threading
import json
import vgamepad as vg
from channels.generic.websocket import WebsocketConsumer

A_BUTTON = vg.XUSB_BUTTON.XUSB_GAMEPAD_A
B_BUTTON = vg.XUSB_BUTTON.XUSB_GAMEPAD_B


class PadConsumer(WebsocketConsumer):

    def connect(self):
        self.timer = None
        self.gamepad = vg.VX360Gamepad()
        self.accept()
        print("connected")
        self.send(text_data="Connected to PadConsumer")

    def on_timeout(self):
        if hasattr(self, "gamepad"):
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

        gas = bool(data.get("gas", False))
        brake = bool(data.get("brake", False))
        left = bool(data.get("left", False))
        right = bool(data.get("right", False))
        simple = data.get("mode") == "simple"   # anything else = standard

        # Standard layout, used by real games
        self.gamepad.right_trigger(value=255 if gas else 0)
        self.gamepad.left_trigger(value=255 if brake else 0)

        if left and not right:
            x = -32768
        elif right and not left:
            x = 32767
        else:
            x = 0

        # Simple mode only: extra signals for basic browser games
        y = 0
        press_a = False
        press_b = False
        if simple:
            if gas and not brake:
                y = 32767
            elif brake and not gas:
                y = -32768
            press_a = gas
            press_b = brake

        self.gamepad.left_joystick(x_value=x, y_value=y)

        # A and B are set every message, so they are always released
        # in standard mode (including right after switching modes)
        if press_a:
            self.gamepad.press_button(button=A_BUTTON)
        else:
            self.gamepad.release_button(button=A_BUTTON)

        if press_b:
            self.gamepad.press_button(button=B_BUTTON)
        else:
            self.gamepad.release_button(button=B_BUTTON)

        self.gamepad.update()
        print("mode:", "simple" if simple else "standard",
              "gas:", gas, "brake:", brake, "left:", left, "right:", right)

        # Watchdog: restart the countdown on every valid message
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