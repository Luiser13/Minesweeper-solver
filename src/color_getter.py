import keyboard,pyautogui
from PIL import ImageGrab

keyboard.wait("p")
current_pos = pyautogui.position()
color = ImageGrab.grab().getpixel(current_pos)
print(color)

keyboard.wait("p")
current_pos = pyautogui.position()
color = ImageGrab.grab().getpixel(current_pos)
print(color)

keyboard.wait("p")
current_pos = pyautogui.position()
color = ImageGrab.grab().getpixel(current_pos)
print(color)

keyboard.wait("p")
current_pos = pyautogui.position()
color = ImageGrab.grab().getpixel(current_pos)
print(color)