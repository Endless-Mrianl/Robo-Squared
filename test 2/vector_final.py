import time

def calculate_vector_magnitude(x1, y1, x2, y2):
    # Calculate the vector components (dx, dy)
    dx = x2 - x1
    dy = y2 - y1

    # Calculate the magnitude of the vector
    magnitude = (dx**2 + dy**2)**0.5

    # Return the vector components and magnitude
    return (dx, dy), magnitude

while True:
    # Open start.txt for reading
    with open('start.txt', 'r') as start_file, open('end.txt', 'r') as end_file, open('meg.txt', 'w') as output_file:
        start_lines = start_file.readlines()
        end_lines = end_file.readlines()

        for i in range(len(start_lines)):
            # Read the coordinates from start.txt and end.txt
            x1, y1 = map(float, start_lines[i].strip().split(','))
            x2, y2 = map(float, end_lines[i].strip().split(','))

            # Calculate vector components and magnitude
            vector_components, magnitude = calculate_vector_magnitude(x1, y1, x2, y2)

            # Write the results to meg.txt
            output_file.write(f"Vector components for case {i + 1}: {vector_components}\n")
            output_file.write(f"Magnitude of the vector for case {i + 1}: {magnitude}\n")

    # Sleep for 1 second before reading the next set of data
    time.sleep(1)
