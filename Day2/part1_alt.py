WAYPOINTS_PATTERN = "roygbv"

def main():
    data_str = ""
    # Read input from a file
    with open("Day2/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            data_str += line.strip()
            
    #data_str = "roygbv"
    # Instead of building the waypoint string, track only the current colour
    # and add up how far each instruction moves the robot.
    final_distance = 0
    position = 0  # index of the current colour in WAYPOINTS_PATTERN (starts at "r")
    for char in data_str:
        final_distance += distance(position, char)
        # The robot started at index 0, so the total distance mod 6 is its current colour
        position = final_distance % 6
    
    
    print(f"Result: {final_distance}")
 
def distance(position, target):
    """Distance from colour index `position` to the next waypoint of colour `target` (1 to 6)."""
    # Target ahead in the pattern: just the difference.
    # Same colour or earlier in the pattern: wrap around into the next cycle.
    if WAYPOINTS_PATTERN.find(target) > position:
        return WAYPOINTS_PATTERN.find(target) - position
    else:
        return len(WAYPOINTS_PATTERN) - position + WAYPOINTS_PATTERN.find(target)
    
if __name__ == "__main__":
    main()