WAYPOINTS_PATTERN = "roygbv"
# - From any colour, the longest move is to repeat that same colour (distance 6).
# - Once that colour runs out, the next-best move is to the colour just BEFORE it
#   in the pattern (distance 5), then the one before that (distance 4), and so on.
#
# Starting at red, the robot uses up every "r", then every "v" (the colour before
# "r"), then every "b", and so on, stepping backwards through the pattern:
#     r -> v -> b -> g -> y -> o
# If a colour is missing, greedy skips to the next available one in that sequence.
# So instead of simulating greedy step by step, we group the instructions by colour
# in this order.
WAYPOINTS_PATTERN_BY_ORDER = "rvbgyo"

def main():
    data_str = ""
    # Read input from a file
    with open("Day2/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            data_str += line.strip()
            
    #data_str = "roygbvroygbvroygbv"
    # Rearrange the program: all "r" first, then all "v", "b", "g", "y", "o"
    new_data_str = ""
    for char in WAYPOINTS_PATTERN_BY_ORDER:
        new_data_str += char * data_str.count(char)
    
    data_str = new_data_str
    del new_data_str

    # Same walk as part 1, now over the rearranged program
    final_distance = 0
    position = 0  # index of the current colour in WAYPOINTS_PATTERN (starts at "r")
    for char in data_str:
        final_distance += distance(position, char)
        # The robot started at index 0, so the total distance mod 6 is its current colour
        position = final_distance % 6
    
    
    print(f"Result: {final_distance}")
 
def distance(position, target):
    """Distance from colour index `position` to the next waypoint of colour `target` (1 to 6)."""
    if WAYPOINTS_PATTERN.find(target) > position:
        return WAYPOINTS_PATTERN.find(target) - position
    else:
        return len(WAYPOINTS_PATTERN) - position + WAYPOINTS_PATTERN.find(target)
    
if __name__ == "__main__":
    main()