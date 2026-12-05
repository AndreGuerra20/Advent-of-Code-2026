WAYPOINTS_PATTERN = "roygbv"
WAYPOINTS_PATTERN_BY_ORDER = "rvbgyo"

def main():
    data_str = ""
    # Read input from a file
    with open("Day2/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            data_str += line.strip()
            
    #data_str = "roygbvroygbvroygbv"
    new_data_str = ""
    for char in WAYPOINTS_PATTERN_BY_ORDER:
        new_data_str += char * data_str.count(char)
    
    data_str = new_data_str
    del new_data_str

    final_distance = 0
    position = 0
    for char in data_str:
        final_distance += distance(position, char)
        position = final_distance % 6
    
    
    print(f"Result: {final_distance}")
 
def distance(position, target):
    if WAYPOINTS_PATTERN.find(target) > position:
        return WAYPOINTS_PATTERN.find(target) - position
    else:
        return len(WAYPOINTS_PATTERN) - position + WAYPOINTS_PATTERN.find(target)
    
if __name__ == "__main__":
    main()