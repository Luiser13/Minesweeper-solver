from PIL import ImageGrab
import pyautogui, keyboard

# Wait to run on press of p
keyboard.wait("p")
#============================================COLORS=================================================
# Light unfilled square (170, 215, 81)
unfilled_sq_color_light = (170, 215, 81)
# Dark unfilled square (162, 209, 73)
unfilled_sq_color_dark = (162, 209, 73)

# Dark filled square (215, 184, 153)
open_filled_sq_color_dark = (215, 184, 153)
# Light filled square (229, 194, 159)
open_filled_sq_color_light = (229, 194, 159)
# Dark open empty square (215, 184, 153)
open_empty_sq_color_dark = (215, 184, 153)
# Light open empty square (229, 194, 159)
open_empty_sq_color_light = (229, 194, 159)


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

numbers_dict = {color_1: 1, color_2: 2, color_3: 3, color_4: 4, color_5: 5, color_6: 6}

others_dict = {unfilled_sq_color_light: 'unfilled_light', unfilled_sq_color_dark: 'unfilled_dark', 
open_filled_sq_color_light: 'open_filled_light', open_filled_sq_color_dark: 'open_filled_dark', 
open_empty_sq_color_light: 'open_empty_light', open_empty_sq_color_dark: 'open_empty_dark', flag_color: 'flag'}
#===================================================================================================

# Main algorithm logic

# Init
# while not solved and not stuck
## screenshot
## reason cells
## list all clicks to be made: if 0 then terminate with: stuck if mines to be found, solved if all mines found
## execute clicks


# Board is 14x18 (rowsxcols) with 40 bombs
# Cells are 37x37 pixels
top_left_corner = (614, 333)
bottom_right_corner = (1287, 855)
cell_size = 37
coord_00 = (632.5, 351.5) # top left corner of cell (0,0)

# Store the pixel coordinates of the center of each cell in a 2D list
coords = [[(0,0) for _ in range(18)] for _ in range(14)]
for row in range(14):
    for col in range(18):
        coords[row][col] = (coord_00[0] + 37*col, coord_00[1] + 37*row)

# Board state
board_state = [[0 for _ in range(18)] for _ in range(14)] #14x18 (rowsxcols)

def update_state(board_state):
    state_img = ImageGrab.grab()

    for i, row in enumerate(coords):
        for j, (x,y) in enumerate(row):
            # Add padding 5 to secure scanning the number
            samples=[(x, y), (x, y+5), (x, y-5), (x+5, y), (x-5, y)]
            int_samples = [(int(x), int(y)) for (x,y) in samples]

            for sample in int_samples:
                cell_color = state_img.getpixel(sample)
                if cell_color in numbers_dict:
                    board_state[i][j] = numbers_dict[cell_color]
                    break
                elif cell_color in others_dict:
                    board_state[i][j] = others_dict[cell_color]
                
                if board_state[i][j] == 0:
                    board_state[i][j] = 'no matches'

                
                #Print to a txt file for debugging
                with open("board_state.txt", "w") as f:
                    for row in board_state:
                        f.write(str(row) + "\n")

update_state(board_state)