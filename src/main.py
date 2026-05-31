from PIL import ImageGrab
import pyautogui, keyboard

# Main algorithm logic

# Init
# while not solved and not stuck
## screenshot
## reason cells
## list all clicks to be made: if 0 then terminate with: stuck if mines to be found, solved if all mines found
## execute clicks

# Board is 18x14 with 40 bombs
top_left_corner = (614, 333)
bottom_right_corner = (1287, 855)

# Cells are 37x37 pixels

# Light unfilled square (170, 215, 81)
unfilled_sq_color_light = (170, 215, 81)
# Dark unfilled square (162, 209, 73)
unfilled_sq_color_dark = (162, 209, 73)

# Light filled square (229, 194, 159)
filled_sq_color_light = (229, 194, 159)
# Dark filled square (215, 184, 153)
filled_sq_color_dark = (215, 184, 153)


# Red flag color (242, 54, 7)
flag_color = (242, 54, 7)

# BOMB COLORS
# 1 bomb in radius color (dark blue)
color_1 = (25, 118, 210)
# 2 bomb in radius color (green)
color_2 = (56, 142, 60)
# 3 bomb in radius color (red)
color_3 = (211, 47, 47)
# 4 bomb in radius color (purple)
color_4 = (123, 31, 162)
# 5 bomb in radius color (orange)
color_5 = (245, 124, 0)
# 6 bomb in radius color (teal)
color_6 = (0, 151, 167)

