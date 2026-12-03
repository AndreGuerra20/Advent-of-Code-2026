import math

def main():
    input_data = []
    # Read input from a file
    with open("Day1/input.txt", "r") as file:
        for line in file:
            # Process each line of the input
            input_data.append(int(line.strip()))
    #print("Input data:", input_data)
    
    # Count the occurrences of each ID in the input data
    count_list = {}
    for id in input_data:
        if id in count_list:
            count_list[id] += 1
        else:
            count_list[id] = 1
    # print("Count list:", count_list)
    
    # Count the occurrences of each ID in the input data
    count_list = sorted(count_list.items(), key=lambda x: x[1], reverse=True) 
    # print("Count list:", count_list) 
    
    # Get the three most common IDs         
    most_common_ids =  [id for id, count in count_list[:3]]  # Get the first three items and extract the IDs
    # print("Most common IDs:", most_common_ids)
    
    result = 1
    for id in most_common_ids:
        result *= id  # Calculate the product of the three most common IDs
    # result = math.prod(most_common_ids)  # Calculate the product of the three most common IDs
    print("Result:", result)  # Print the result

if __name__ == "__main__":
    main()