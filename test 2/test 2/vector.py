def calculate_vector_magnitude(ini_list):
    res = ini_list.strip('][').split(', ')
    x1, y1, x2, y2 = map(int, res)  # Convert string values to integers

    # Calculate the vector components (dx, dy)
    dx = x2 - x1
    dy = y2 - y1

    # Calculate the magnitude of the vector
    magnitude = (dx**2 + dy**2)**0.5

    print(x1,y1,x2,y2)

    # Return the vector components and magnitude
    return (dx, dy), magnitude

# Define the initial string containing the list of coordinates
ini_list = "[124, 534, 1232, 3222]"

# Call the function and store the results
vector_components, magnitude = calculate_vector_magnitude(ini_list)

# Print the vector components and magnitude
print(f"Vector components: {vector_components}")
print(f"Magnitude of the vector: {magnitude}")
