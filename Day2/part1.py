WAYPOINTS_PATTERN = "roygbv"

def main():
    data_str = ""
    # Read input from a file
    with open("Day2/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            data_str += line.strip()
            
    #data_str = "roygbv"
    
    waypoints = WAYPOINTS_PATTERN * len(data_str)  # Repeat the waypoints pattern to match the length of the input data
    
    waypoints_pointer = 0
    for char in data_str:
        waypoints_pointer += 1  # Move to the next waypoint
        while waypoints_pointer < len(waypoints) and waypoints[waypoints_pointer] != char:
            waypoints_pointer += 1
                
    result = waypoints_pointer  # Add 1 to convert from 0-based index to 1-based position
    print(f"Result: {result}")
    
if __name__ == "__main__":
    main()