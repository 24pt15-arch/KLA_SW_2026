# I have Started from a Base Hexagon from the  Left bottom ,placing the Hexagon Bottom on x-axis 
# EXpanded the HExagon recursively in all 3 sides
# Stopped when the points go beyond the CAse_Area Coordinates
# Important !!! had a visited dictinory to ignore duplicate Centres


import json
import math

Output = [] #Final Matrix

with open("Milestone1_input(1).json") as file:
    data = json.load(file)

def expand(x,y,w,h,a):
    hexagon_height = math.pow(3, 0.5) * a
    hexagon_width =a/2  

    Top_Left = [x,y+hexagon_height]
    Top_Right = [x+a,y+hexagon_height]
    Middle_Right = [x+a+hexagon_width,y+hexagon_height/2]
    Bottom_Right = [x+a,y]

    first_centre = [x+a/2,y+hexagon_height/2]
    centres = [first_centre]  
    
    # Having This Since Same Centre Shouldnt Repeat
    visited = {(round(first_centre[0], 6), round(first_centre[1], 6))}

    def check(A, B):
        if (A[0] >= x + w and B[0] >= x + w) or (A[1] >= y + h and B[1] >= y + h):
            return True
        return False

    def expand_top(TL, TR, curr_centre):
        if check(TL, TR):
            return
        next_centre = [curr_centre[0], curr_centre[1] + hexagon_height]
        key = (round(next_centre[0], 6), round(next_centre[1], 6))

        if key in visited:
            return
        visited.add(key)
        centres.append(next_centre)

        BR_next = [TR[0], TR[1]]
        TL_next = [TL[0], TL[1] + hexagon_height]
        TR_next = [TR[0], TR[1] + hexagon_height]
        MR_next = [TR[0] + hexagon_width, TR[1] + hexagon_height / 2]

        expand_top(TL_next, TR_next, next_centre)
        expand_top_right(TR_next, MR_next, next_centre)
        expand_bottom_right(MR_next, BR_next, next_centre)

    def expand_top_right(TR, MR, curr_centre):
        if check(TR, MR):
            return
        
        next_centre = [curr_centre[0] + a + hexagon_width, curr_centre[1] + hexagon_height / 2]
        key = (round(next_centre[0], 6), round(next_centre[1], 6))

        if key in visited:
            return
        visited.add(key)
        centres.append(next_centre)

        TL_next = [TR[0] + hexagon_width, TR[1] + hexagon_height / 2]
        TR_next = [TR[0] + hexagon_width + a, TR[1] + hexagon_height / 2]
        MR_next = [TR[0] + 2 * hexagon_width + a, TR[1]]
        BR_next= [MR[0] + a, MR[1]]

        expand_top(TL_next, TR_next, next_centre)
        expand_top_right(TR_next, MR_next, next_centre)
        expand_bottom_right(MR_next, BR_next, next_centre)

    def expand_bottom_right(MR, BR, curr_centre):
        if check(MR, BR):
            return
        next_centre = [curr_centre[0] + a + hexagon_width, curr_centre[1] - hexagon_height / 2]
        key = (round(next_centre[0], 6), round(next_centre[1], 6))
        if key in visited:
            return
        visited.add(key)
        centres.append(next_centre)

        TL_next = [MR[0], MR[1]]
        TR_next = [MR[0] + a, MR[1]]
        MR_next = [BR[0] + 2 * hexagon_width + a, BR[1]]
        BR_next = [MR[0] + a, MR[1] - hexagon_height]

        expand_top(TL_next, TR_next, next_centre)
        expand_top_right(TR_next, MR_next, next_centre)
        expand_bottom_right(MR_next, BR_next, next_centre)

            # Initial Call From Base Hexagon
    expand_top(Top_Left, Top_Right, first_centre)
    expand_top_right(Top_Right, Middle_Right, first_centre)
    expand_bottom_right(Middle_Right, Bottom_Right, first_centre)

    return centres

for i in data:
    side = i["side"]
    tcase = []
    for j in i["care_areas"]:
        tcase.append(expand(j[0], j[1], j[2], j[3], side))
    Output.append(tcase)

with open("MileStone1_Output.json", "w", encoding="utf-8") as file:
    json.dump(Output, file, indent=4)
