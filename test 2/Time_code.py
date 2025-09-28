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
    
class Robot:
    def __init__(self, wheel_radius, wheel_distance, motor_resolution):
        self.wheel_radius = wheel_radius
        self.wheel_distance = wheel_distance
        self.motor_resolution = motor_resolution

    def move(self, dx, dy):
        # Calculate the linear and angular velocities
        linear_velocity = math.sqrt(dx**2 + dy**2)
        angular_velocity = math.atan2(dy, dx)

        # Calculate the wheel speeds
        left_speed = (linear_velocity - (angular_velocity * self.wheel_distance / 2)) / self.wheel_radius
        right_speed = (linear_velocity + (angular_velocity * self.wheel_distance / 2)) / self.wheel_radius

        return left_speed, right_speed

# Parameters for the robot
wheel_radius = 0.11  # meters
wheel_distance = 0.25  # meters (25 cm)
motor_resolution = 1.8  # degrees per step

def calculate_time(magnitude, left_speed, right_speed):
    left_time = magnitude / left_speed
    right_time = magnitude / right_speed
    return left_time, right_time

# Function to write vectors and magnitudes to mag.txt
def write_time(left_time, right_time):
    
    try:
        # Write to file
        with open('step.txt', 'w') as f:
            f.write("Left wheel time: " + str(left_time) + "\nRight wheel time: " + str(right_time))

    except Exception as e:
        print("Error occurred while writing to file:", e)


# Main function
def main():
    while True:
        # Calculating vectors and magnitudes
        vector, magnitude = calculate_vectors_and_magnitudes()

        if vector is not None and magnitude is not None:
            # Creating robot instance
            robot = Robot(wheel_radius, wheel_distance, motor_resolution)

            # Calculating left and right speeds
            left_speed, right_speed = robot.move(vector[0], vector[1])

            # Calculating time for left and right wheels
            left_time, right_time = calculate_time(magnitude, left_speed, right_speed)

            # Writing time to file
            write_time(left_time, right_time)

            # Printing time
            print(f"Left wheel time: {left_time}\nRight wheel time: {right_time}")
        else:
            print("Skipping this iteration due to error in file reading.")

        # Wait for 1 second
        time.sleep(0.75)

if __name__ == "__main__":
    main()
