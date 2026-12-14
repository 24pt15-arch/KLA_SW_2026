import json
import math
Output=[]  #Final Matrix
with open("Milestone1_input.json") as file:
    data=json.load(file)

def expand(x,y,w,h,a):
    
    hexagon_height=math.pow(3,0.5)*a
    hexagon_width=math.pow(a**2-hexagon_height**2/4,0.5)  # Not the Original Width
    Top_Left=[x,y+hexagon_height]
    Top_Right=[x+a,y+hexagon_height]
    Middle_Right=[x+a+hexagon_width,y+hexagon_height/2]
    Bottom_Right=[x+a,y]

    centres=[x+a/2,y+hexagon_height/2]  # Centre of First Hexagon


    #Innner Functions to Expand the Base Hexagon
    def check(A,B):
        if (A[0]>=x+w and A[1]>=y+h) and (B[0]>=x+w and B[1]>=y+h):
             return True
        return False 

    
    def expand_top(TL,TR,curr_centre):
        if check(TL,TR):
            return
        curr_centre=[curr_centre[0],curr_centre[1]+hexagon_height]
        centres.append(curr_centre)

        Bottom_Right=[TR[0],TR[1]]

        Top_Left=[TL[0],TL[1]+hexagon_height]
        Top_Right=[TR[0],TR[1]+hexagon_height]

        Middle_Right=[TR[0]+hexagon_width,TR[1]+hexagon_height/2]


        expand_top(Top_Left,Top_Right,centres[0]) # Expanding through Top
        exapand_top_right(Top_Right,Middle_Right,centres[0])  # Expanding through Top Right
        expand_bottom_right(Middle_Right,Bottom_Right,centres[0]) # Expanding through Bottom Right
        
            
    def exapand_top_right(TR,MR,curr_centre):
        if check(TR,MR):
            return
        curr_centre=[curr_centre[0]+a+hexagon_width,curr_centre[1]+hexagon_height/2]
        centres.append(curr_centre)

        Top_Left=[TR[0]+hexagon_width,TR[1]+hexagon_height/2]
        Top_Right=[TR[0]+hexagon_width+a,TR[1]+hexagon_height/2]

        Middle_Right=[TR[0]+2*hexagon_width+a,TR[1]]

        Bottom_Right=[MR[0]+a,MR[1]]

        expand_top(Top_Left,Top_Right,curr_centre) # Expanding through Top
        exapand_top_right(Top_Right,Middle_Right,curr_centre)  # Expanding through Top Right
        expand_bottom_right(Middle_Right,Bottom_Right,curr_centre) # Expanding through Bottom Right
        

    def expand_bottom_right(MR,BR,curr_centre):
        if check(MR,BR):
            return
        curr_centre=[curr_centre[0]+a+hexagon_width,curr_centre[1]-hexagon_height/2]
        centres.append(curr_centre)

        Top_Left=[MR[0],MR[1]]
        Top_Right=[MR[0]+a,MR[1]]

        Middle_Right=[BR[0]+2*hexagon_width+a,BR[1]]

        Bottom_Right=[MR[0]+a,MR[1]-hexagon_height]

        expand_top(Top_Left,Top_Right,curr_centre) # Expanding through Top
        exapand_top_right(Top_Right,Middle_Right,curr_centre)  # Expanding through Top Right
        expand_bottom_right(Middle_Right,Bottom_Right,curr_centre) # Expanding through Bottom Right
        
    
    
    expand_top(Top_Left,Top_Right,centres) # Expanding through Top
    exapand_top_right(Top_Right,Middle_Right,centres)  # Expanding through Top Right
    expand_bottom_right(Middle_Right,Bottom_Right,centres) # Expanding through Bottom Right

    return centres

for i in data:
    side=i["side"]
    tcase=[]
    for j in i["care_areas"]:
        tcase.append(expand(j[0],j[1],j[2],j[3],side))
    Output.append(tcase)
print(Output) 