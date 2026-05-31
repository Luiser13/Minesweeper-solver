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

# Light unfilled square (170, 215, 81)
unfilled_sq_color_1 = (170, 215, 81)

# Dark unfilled square (162, 209, 73)
unfilled_sq_color_2 = (162, 209, 73)