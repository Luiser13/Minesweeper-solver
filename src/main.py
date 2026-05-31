from PIL import ImageGrab
import pyautogui, keyboard

# Main algorithm logic

# Init
# while not solved and not stuck
## screenshot
## reason cells
## list all clicks to be made: if 0 then terminate with: stuck if mines to be found, solved if all mines found
## execute clicks

screen_size = ImageGrab.grab().size

keyboard.wait('p')
# Capture unfilled cells
cursor_position = pyautogui.position()
# Unfilled 1 
unfilled_var_1 = ImageGrab.grab().getpixel((cursor_position))
print(unfilled_var_1)

keyboard.wait('p')
# Capture unfilled cells
cursor_position = pyautogui.position()
# Unfilled 2
unfilled_var_2 = ImageGrab.grab().getpixel((cursor_position))
print(unfilled_var_2)