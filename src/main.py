from PIL import ImageGrab
import pyautogui, keyboard, time

#============================================COLORS=================================================
# Light unopened square (170, 215, 81)
unrevealed_sq_color_light = (170, 215, 81)
# Dark unopened square (162, 209, 73)
unrevealed_sq_color_dark = (162, 209, 73)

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

numbers_dict = {color_1: '1', color_2: '2', color_3: '3', color_4: '4', color_5: '5', color_6: '6'}

others_dict = {
    unrevealed_sq_color_light: 'unrevealed', 
    unrevealed_sq_color_dark: 'unrevealed', 
    open_filled_sq_color_light: 'revealed', 
    open_filled_sq_color_dark: 'revealed', 
    open_empty_sq_color_light: 'revealed', 
    open_empty_sq_color_dark: 'revealed', 
    flag_color: 'flag'
    }
#===================================================================================================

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
    time.sleep(0.5)
    state_img = ImageGrab.grab()

    for i, row in enumerate(coords):
        for j, (x,y) in enumerate(row):
            # Check flag first and then the red pixels are in upper portion, not center
            flag_samples = [(int(x), int(y-8)), (int(x), int(y-10)), (int(x-4), int(y-8)), (int(x+4), int(y-8))]
            if any(state_img.getpixel(s) == flag_color for s in flag_samples):
                board_state[i][j] = 'flag'
                continue

            samples = [(x, y), (x, y+2), (x, y-2), (x+2, y), (x-2, y)]
            int_samples = [(int(x), int(y)) for (x,y) in samples]

            for sample in int_samples:
                cell_color = state_img.getpixel(sample)
                if cell_color in numbers_dict:
                    board_state[i][j] = numbers_dict[cell_color]
                    break
                elif cell_color in others_dict:
                    board_state[i][j] = others_dict[cell_color]
                    break

'''
Main solve algorithm logic:

first click at center

while not solved and not stuck

-update_state(board_state)

-reason flags (if nr of unrevealed cells in radius = cell number then mark all unreveals as flags)
-schedule flags
-reason empties (if nr of flags around = cell number then reveal the remainings)
-schedule clicks

--if schedule is empty then check
---if there are no unopened cells
----return solved
---if there are unopened cells
----return stuck

-perform flags and clicks
'''

# Aux function to hack nasa
def get_neighbors(i,j):
    ansatz_neighbors = [(i+1,j-1),(i+1,j),(i+1,j+1),(i,j-1),(i,j+1),(i-1,j-1),(i-1,j),(i-1,j+1)]
    return [n for n in ansatz_neighbors if 0 <= n[0] <= 13 and 0 <= n[1] <= 17]

# Aux function to count unrevealed cells and flagged cells
def count(i,j,board_state):

    neighbors = get_neighbors(i,j)

    flag_count = 0
    revealed_count = 0
    unrevealed_count = 0

    for neighbor in neighbors:
        if board_state[neighbor[0]][neighbor[1]] == 'flag':
            flag_count += 1
        elif board_state[neighbor[0]][neighbor[1]] == 'revealed' or board_state[neighbor[0]][neighbor[1]] in numbers_dict.values():
            revealed_count += 1
        elif board_state[neighbor[0]][neighbor[1]] == 'unrevealed':
            unrevealed_count += 1
        
    return flag_count, revealed_count, unrevealed_count

    

# Aux function to make a list of coords to flag
def queue_flags(i,j,board_state):

    count_result = count(i,j,board_state)

    # If the number of unrevealed is eq to the cell value then all unrevealed neighbors are bombs
    if board_state[i][j] in ('unrevealed', 'flag', 'revealed', 0):
        return None
    if count_result[0] + count_result[2] == int(board_state[i][j]):
        neighbors = get_neighbors(i,j)
        return [coords[n[0]][n[1]] for n in neighbors if board_state[n[0]][n[1]] == 'unrevealed']


# Aux function to make a list of coords to click
def queue_safes(i,j,board_state):

    count_result = count(i,j,board_state)

    # If the number of flags is eq to the cell value then all unrevealed neighbors are safe
    if board_state[i][j] in ('unrevealed', 'flag', 'revealed', 0):
        return None
    if count_result[0] == int(board_state[i][j]):
        neighbors = get_neighbors(i,j)
        return [coords[n[0]][n[1]] for n in neighbors if board_state[n[0]][n[1]] == 'unrevealed']



def solve():

    #initialize with press of p
    keyboard.wait("p")

    # Do the first click in the center for optimal start (Cell 6,8)
    pyautogui.click(*coords[7][9])
    
    # Binary values for the loop
    solved = False
    stuck = False

    # Click schedule
    toClick = set()
    # Flag schedule
    toFlag = set()

    while not solved and not stuck:

        update_state(board_state)

        for i, row in enumerate(board_state):
            for j, cell in enumerate(row):
                toFlag.update(queue_flags(i,j,board_state) or [])
                toClick.update(queue_safes(i,j,board_state) or [])

        # Check binary values
        if not toClick and not toFlag:
            if any('unrevealed' in r for r in board_state):
                stuck = True
            else:
                solved = True
        
        # Perform flags
        for flag in toFlag:
            pyautogui.click(*flag, button="Secondary")
        toFlag.clear()
       
        # Perform reveals
        for click in toClick:
            pyautogui.click(*click, button="Primary")
        toClick.clear()

solve()