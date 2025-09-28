import math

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

# Provide the vector (1, -2) for movement
dx, dy = 0, 4
left_steps, right_steps = my_robot.move(dx, dy)

print("Left wheel steps:", left_steps)
print("Right wheel steps:", right_steps)