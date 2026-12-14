# I have Started from a Base Hexagon from the  Left bottom ,placing the Hexagon Bottom on x-axis 
# EXpanded the HExagon recursively in all 3 sides
# Stopped when the points go beyond the CAse_Area Coordinates
# Important !!! had a visited dictinory to ignore duplicate Centres

import json
import math

Output = []  # Final Matrix
with open("Milestone1_input(1).json") as file:
    data = json.load(file)

def expand(x, y, w, h, a):

    hexagon_height = math.pow(3, 0.5) * a
    hexagon_width = math.pow(a**2 - hexagon_height**2 / 4, 0.5)  # Not the Original Width (= a/2)
    Top_Left = [x, y + hexagon_height]
    Top_Right = [x + a, y + hexagon_height]
    Middle_Right = [x + a + hexagon_width, y + hexagon_height / 2]
    Bottom_Right = [x + a, y]

    centres = [[x + a / 2, y + hexagon_height / 2]] 
    visited = {(round(centres[0][0], 6), round(centres[0][1], 6))}  

    # Inner Functions to Expand the Base Hexagon
    def check(new_centre):                          
        cx, cy = new_centre
        inside = (cx - a < x + w and cx + a > x and
                  cy - hexagon_height / 2 < y + h and cy + hexagon_height / 2 > y)
        key = (round(cx, 6), round(cy, 6))
        if not inside or key in visited:            
            return True
        visited.add(key)
        return False

    def expand_top(TL, TR, curr_centre):
        curr_centre = [curr_centre[0], curr_centre[1] + hexagon_height]
        if check(curr_centre):                      
            return
        centres.append(curr_centre)

        Bottom_Right = [TR[0], TR[1]]
        Top_Left = [TL[0], TL[1] + hexagon_height]
        Top_Right = [TR[0], TR[1] + hexagon_height]
        Middle_Right = [TR[0] + hexagon_width, TR[1] + hexagon_height / 2]

        expand_top(Top_Left, Top_Right, curr_centre)                
        exapand_top_right(Top_Right, Middle_Right, curr_centre)     
        expand_bottom_right(Middle_Right, Bottom_Right, curr_centre)  

    def exapand_top_right(TR, MR, curr_centre):
        curr_centre = [curr_centre[0] + a + hexagon_width, curr_centre[1] + hexagon_height / 2]
        if check(curr_centre):                      
            return
        centres.append(curr_centre)

        Top_Left = [TR[0] + hexagon_width, TR[1] + hexagon_height / 2]
        Top_Right = [TR[0] + hexagon_width + a, TR[1] + hexagon_height / 2]
        Middle_Right = [TR[0] + 2 * hexagon_width + a, TR[1]]
        Bottom_Right = [MR[0] + a, MR[1]]

        expand_top(Top_Left, Top_Right, curr_centre)
        exapand_top_right(Top_Right, Middle_Right, curr_centre)
        expand_bottom_right(Middle_Right, Bottom_Right, curr_centre)

    def expand_bottom_right(MR, BR, curr_centre):
        curr_centre = [curr_centre[0] + a + hexagon_width, curr_centre[1] - hexagon_height / 2]
        if check(curr_centre):                    
            return
        centres.append(curr_centre)

        Top_Left = [MR[0], MR[1]]
        Top_Right = [MR[0] + a, MR[1]]
        Middle_Right = [BR[0] + 2 * hexagon_width + a, BR[1]]
        Bottom_Right = [MR[0] + a, MR[1] - hexagon_height]

        expand_top(Top_Left, Top_Right, curr_centre)
        exapand_top_right(Top_Right, Middle_Right, curr_centre)
        expand_bottom_right(Middle_Right, Bottom_Right, curr_centre)

    expand_top(Top_Left, Top_Right, centres[0])              
    exapand_top_right(Top_Right, Middle_Right, centres[0])   
    expand_bottom_right(Middle_Right, Bottom_Right, centres[0])  

    return centres


for i in data:
    side = i["side"]
    tcase = []
    for j in i["care_areas"]:
        tcase.extend(expand(j[0], j[1], j[2], j[3], side))  
    Output.append(tcase)
formatted_rows = [
    "[" + ", ".join(f"[{pt[0]:.6f}, {pt[1]:.6f}]" for pt in row) + "]"
    for row in Output
]
with open("MileStone1_Output.json", "w", encoding="utf-8") as file:
    file.write("[\n" + ",\n".join(formatted_rows) + "\n]")




