import math
import time

# Function to calculate the magnitude of a vector
def calculate_magnitude(vector):
    return math.sqrt(vector[0] ** 2 + vector[1] ** 2)

# Function to read start and end points from files and calculate vectors and magnitudes
def calculate_vectors_and_magnitudes():
    try:
        # Reading start point from start.txt
        with open('start.txt', 'r') as f:
            start_point = eval(f.read())

        # Reading end point from end.txt
        with open('end.txt', 'r') as f:
            end_point = eval(f.read())

        # Calculating vector
        vector = (end_point[0] - start_point[0], end_point[1] - start_point[1])

        # Calculating magnitude
        magnitude = calculate_magnitude(vector)

        return vector, magnitude
    except Exception as e:
        print("Error occurred while reading files:", e)
        return None, None

# Function to write vectors and magnitudes to mag.txt
def write_vectors_and_magnitudes(vector, magnitude):
    try:
        with open('mag.txt', 'w') as f:
            f.write(f"Vector: {vector}\nMagnitude: {magnitude}")
            print("Data written to mag.txt")
    except Exception as e:
        print("Error occurred while writing to mag.txt:", e)

# Main function
old_vector = None

def main():
    global old_vector
    while True:
        # Calculating vectors and magnitudes
        vector, magnitude = calculate_vectors_and_magnitudes()

        if vector is not None and magnitude is not None:
            # Check if the vector is not changing
            if old_vector is not None and vector == old_vector:
                vector = (0, 0)  # Set the vector to zero

            # Writing vectors and magnitudes to mag.txt
            write_vectors_and_magnitudes(vector, magnitude)

            # Printing vectors and magnitudes
            print(f"Vector: {vector}, Magnitude: {magnitude}")

            # Update old vector
            old_vector = vector
        else:
            print("Skipping this iteration due to error in file reading.")

        # Wait for 0.5 seconds
        time.sleep(0.5)


if __name__ == "__main__":
    main()
