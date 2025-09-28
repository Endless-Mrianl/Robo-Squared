import math
import time

# Function to calculate the magnitude of a vector
def calculate_magnitude(vector):
    return math.sqrt(vector[0] ** 2 + vector[1] ** 2)

# Function to read start and end points from files and calculate vectors and magnitudes
def calculate_vectors():
    try:
        # Reading start point from start.txt
        with open('start.txt', 'r') as f:
            start_point = eval(f.read())

        # Reading end point from end.txt
        with open('end.txt', 'r') as f:
            end_point = eval(f.read())

        # Calculating vector
        vector = (end_point[0] - start_point[0], end_point[1] - start_point[1])


        return vector, 
    except Exception as e:
        print("Error occurred while reading files:", e)
        return None, None

# Function to write vectors and magnitudes to mag.txt
def write_vectors(vector, ):
    try:
        with open('mag.txt', 'w') as f:
            f.write(str(vector))
            print("Data written to mag.txt")
    except Exception as e:
        print("Error occurred while writing to mag.txt:", e)

old_start_point = None
old_end_point = None

def main():
    global old_start_point, old_end_point
    while True:
        # Calculating vectors and magnitudes
        vector,= calculate_vectors()

        if vector is not None:
            # Read start and end points
            start_point, end_point = vector

            # Check if start and end points remain unchanged
            if (old_start_point is not None and old_end_point is not None and
                    start_point == old_start_point and end_point == old_end_point):
                # If unchanged, set vector and magnitude to zero
                vector = (0, 0)

            # Writing vectors and magnitudes to mag.txt
            write_vectors(vector)

            # Printing vectors and magnitudes
            print(f" {vector}")

            # Update old start and end points
            old_start_point = start_point
            old_end_point = end_point
        else:
            print("Skipping this iteration due to error in file reading.")

        # Wait for 0.5 seconds
        time.sleep(0.75)



if __name__ == "__main__":
    main()
