from math import e
import pandas as pd

def cover_the_room(plan,start_i,start_j):
    """
    Cover the room with X and detects room name and chairs
    Args:
        plan (pandas.DataFrame): The plan
        start_i (int): The starting row
        start_j (int): The starting column
    Returns:
        tuple: The plan and the detections
    """
    i = start_i
    j = start_j
    detections = []
    is_lean = False
    max_rows, max_cols = plan.shape
    
    while i < max_rows and j < max_cols:
        current_char = plan.iloc[i, j]    
        if current_char == " " or current_char == "A": #Covering the space or the starting point
            plan.iloc[i, j] = "x"
            j += 1
        elif current_char == "|" or current_char == "1": #New line starting from the starting point
            i += 1
            j = start_j           

            # Finding out where the wall of this space begins.
            # is it startring where the was first startdes or should I
            # go backward?
            while j>1 and plan.iloc[i, j-1] not in ["|","/","2","1","3","+"] :
                j -=1
        elif current_char == "Z":  #Finish the room
            return (plan, detections)
        elif  current_char == "-": #Skip the wall
            j += 1 
        elif current_char == "2": #New room from the next column
            j += 1
            start_j = j
        elif current_char == "":
            j += 1
            start_j = j-1
            is_lean = True
        else:
            detections.append(plan.iloc[i, j])
            j += 1    
    return (plan, detections)





def mark_the_room(plan):
    """
    Mark the start, end points of the room. Also mark the outer corners.
    Args:
        plan (pandas.DataFrame): The plan
    Returns:
        tuple: The plan and the detections
    """
    updated_plan = plan.copy()
    starts = []
    for i in range(1,plan.shape[0]-1):
        for j in range(1,plan.shape[1]-1):
            # print(f"i: {i}, j: {j}, plan: {plan.iloc[i, j]}")
            is_on_buttom_corner = plan.iloc[(i+1),(j+1)] == "+" \
                and plan.iloc[(i+1),(j)] == "-" \
                and plan.iloc[(i),(j+1)] == "|"
            is_on_buttom_corner2 = plan.iloc[(i+1),(j)] == "+" \
                and plan.iloc[(i),(j)] != "|" \
                and plan.iloc[i, j+1]  == "/"
          
            
            is_on_top_corner = plan.iloc[(i-1),(j-1)] == "+" \
                and plan.iloc[(i-1),(j)] == "-" \
                and plan.iloc[i, j-1]  == "|"
            is_outer_corner1 = plan.iloc[(i),(j+1)] == "+"\
                and plan.iloc[(i-1),(j+1)] == "|" \
                and plan.iloc[i, j+2]  == "-"
            is_outer_corner2 = plan.iloc[(i),(j)] == "+"\
                and plan.iloc[(i),(j-1)] == "-" \
                and plan.iloc[i+1, j]  == "|"
            is_outer_corner3 = plan.iloc[(i),(j)] == "+"\
                and plan.iloc[i+1, j-1]  == f"/"
                 

            if is_on_buttom_corner: #or is_on_buttom_corner2:
                updated_plan.iloc[i, j] = "Z"
            if is_on_buttom_corner2:
                updated_plan.iloc[i, j] = "Z"
            if is_on_top_corner:
                starts.append((i, j))
                updated_plan.iloc[i, j] = "A"
            if is_outer_corner1:
                updated_plan.iloc[i, j+1] = "1"
            if is_outer_corner2:
                updated_plan.iloc[i, j] = "2"
            if is_outer_corner3:
                updated_plan.iloc[i, j] = "3"
    updated_plan.to_csv("data/output/rooms_with_start_and_end_points.txt", index=False ,header=False)
    return (starts,updated_plan)


def parse_detections(detections):  
    """
    Parse the detections to get the room name and the character counts
    
    Args:
        detections (list): The list of detections
    Returns:
        tuple: The character counts and the room name
    """
    detections = "".join(detections)
    if detections.__contains__("xxxxx"):
        return ({'C': 0, 'W': 0, 'P': 0, 'S': 0}, "")
    ############ Extract room name ############
    import re
    room_name = re.findall(r'\((.*?)\)', ''.join(map(str, detections)))[0]
    detections = detections.replace(f"({room_name})", "")
    ############ Count Chairs ############
    from collections import Counter
    char_counts = Counter(detections)
    return (char_counts, room_name)





def print_results(total_chair_counts, room_chairs):
    """
    Print the results based on the requested format  
    as the system is super old 🤦🏻‍♀️
    Args:
        total_chair_counts (dict): The total chair counts
        room_chairs (dict): The room chairs
    """
    total_chair_counts = dict(sorted(total_chair_counts.items(),reverse=True))
    room_chairs = dict(sorted(room_chairs.items()))
    print(f"total:")
    print( ", ".join([f"{key}: {value}" for key, value in total_chair_counts.items()]))
    for room_name, chair_count in room_chairs.items():
        print(f"{room_name}:")
        print( ", ".join([f"{key}: {value}" for key, value in chair_count.items()]))



if __name__ == "__main__":   
    # Initialize my variables
    total_chair_counts = {'C': 0, 'W': 0, 'P': 0, 'S': 0}
    room_chairs = {}

    # Read the housse Plan and add 2 empty columns to the right just to make loops work
    with open("data/rooms.txt", "r") as f:
        lines = f.readlines()    
    plan = pd.DataFrame([list(line.rstrip('\n')) for line in lines])
    plan[len(plan.columns)] = " "
    plan[len(plan.columns)] = " "


    (starting_points, plan)             = mark_the_room(plan) # Mark the start, end points of the room. Also mark the outer corners.
    # Cover the rooms and count the chairs
    for start_i_j in starting_points:
        (selected_i,selected_j)         = start_i_j
        (plan ,detections)              = cover_the_room(plan, selected_i, selected_j) # Cover the room and get the detections
        chair_count_in_room, room_name  = parse_detections(detections) # Parse the detections to get the room name and the character counts  
        if room_name != "":
            room_chairs[room_name] = chair_count_in_room       
            plan.to_csv(f"data/output/rooms_[{start_i_j}]_[{room_name}].txt", index=False ,header=False)
            total_chair_counts['W'] += chair_count_in_room.get('W', 0)
            total_chair_counts['C'] += chair_count_in_room.get('C', 0)
            total_chair_counts['P'] += chair_count_in_room.get('P', 0)
            total_chair_counts['S'] += chair_count_in_room.get('S', 0)
    

    print_results(total_chair_counts, room_chairs)
