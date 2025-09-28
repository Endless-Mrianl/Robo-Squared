import math
import time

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

        # Convert wheel speeds to steps (assuming steps per rotation = 360 * motor_resolution)
        left_steps = int(left_speed * 360 * self.motor_resolution)
        right_steps = int(right_speed * 360 * self.motor_resolution)

        return left_steps, right_steps

# Parameters for the robot
wheel_radius = 0.11  # meters
wheel_distance = 0.25  # meters (25 cm)
motor_resolution = 1.8  # degrees per step

# Create the robot instance
my_robot = Robot(wheel_radius, wheel_distance, motor_resolution)

# Continuously read data from mag.txt and write results to step.txt
while True:
    with open('mag.txt', 'r') as infile, open('step.txt', 'a') as outfile:
        for line in infile:
            # Parse the line to get dx and dy values
            dx, dy = map(float, line.strip()[1:-1].split(','))

            # Calculate steps for the given dx and dy
            left_steps, right_steps = my_robot.move(dx, dy)

            # Write the results to step.txt
            outfile.write(f"Left wheel steps: {left_steps}\n")
            outfile.write(f"Right wheel steps: {right_steps}\n")
    
    # Sleep for 0.75 seconds before reading again
    time.sleep(0.75)
