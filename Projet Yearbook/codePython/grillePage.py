from PIL import Image
from pageBlanche import tramePageBlanche

def grillePage():
    page = tramePageBlanche
    cols = 3 
    rows = 5
    totalCases = cols*rows
    page_width = 1240
    page_height = 1754
    gap_width = 200
    gap_height = 30
    case_width = 150
    case_height = 200
    grid_Width = (cols*case_width) + (cols -1) * gap_width
    grid_height = (rows*case_height) + (rows - 1) * gap_height
    start_x = (page_width-grid_Width) // 2
    start_y = (page_height - ((5*case_height) + (5*gap_height))) //2
    return totalCases, case_height, case_width, cols, gap_width, gap_height, start_x, start_y

grillePage()
