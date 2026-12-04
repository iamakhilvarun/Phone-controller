import vgamepad as vg
import keyboard
import time
gamepad = vg.VX360Gamepad()
print("Virtual Xbox controller created!")

print("hold 'W' to accelarate, hold 'S' to brake")
print("hold 'A' to turn left, hold 'D' to turn right")
# press a button to wake the device up
gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
gamepad.update()
time.sleep(0.5)
gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
gamepad.update()
time.sleep(0.5)

while(True):
    # accelrate logic
    if keyboard.is_pressed('W'):
        print("'W' is being held down")
        gamepad.left_trigger(value=255)
    else:
        gamepad.left_trigger(value=0)
    
    # break logic
    if keyboard.is_pressed('S'):
        print("'S' is being held down")
        gamepad.right_trigger(value=255)
    else :
        gamepad.right_trigger(value=0)
    
    # turn left logic
    if keyboard.is_pressed('A'):
        print("'A' is being held down")
        gamepad.left_joystick(x_value=-32768, y_value=0)

    # turn right logic
    elif keyboard.is_pressed('D'):
        print("'D' is being held down")
        gamepad.left_joystick(x_value=32767, y_value=0)
    
    else:
        gamepad.left_joystick(x_value=0, y_value=0)
    
    # update windows about the current state of controller
    gamepad.update()
    time.sleep(0.05)

