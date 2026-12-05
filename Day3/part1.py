def main():
    data_array = []
    # Read input from a file
    with open("Day3/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            data_array_line = []
            for char in line.strip():
                data_array_line.append(char)
            data_array.append(data_array_line)
    
    number_of_squares = 0
    for r, row in enumerate(data_array):
        for c1, char in enumerate(row):
            if char == '#':
                # Find a tree to right of the current position
                first_tree_column = c1
                index = first_tree_column
                while index < len(row) - 1:
                    index += 1
                    if row[index] == '#':
                        # Found a tree to the right
                        second_tree_column = index
                        # Need to find 2 more trees bellow the ones found
                        # With the same distance between them (They are in a square)
                        distance = second_tree_column - first_tree_column
                        row_below = r + distance
                        if row_below < len(data_array) \
                          and data_array[row_below][first_tree_column] == '#' \
                          and data_array[row_below][second_tree_column] == '#':
                            number_of_squares += 1
            else:
                continue
    
                
    print(f"Number of squares: {number_of_squares}")    
if __name__ == "__main__":
    main()