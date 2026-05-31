import keyboard,pyautogui
from PIL import ImageGrab

keyboard.wait("p")
current_pos = pyautogui.position()
color_1 = ImageGrab.grab().getpixel(current_pos)
print(color_1)

keyboard.wait("p")
current_pos = pyautogui.position()
color_2 = ImageGrab.grab().getpixel(current_pos)
print(color_2)

keyboard.wait("p")
current_pos = pyautogui.position()
color_3 = ImageGrab.grab().getpixel(current_pos)
print(color_3)

