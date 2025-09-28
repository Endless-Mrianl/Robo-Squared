import math

# Constants
MOTOR_RESOLUTION = 200  # Steps per rotation
WHEEL_RADIUS = 0.11  # meters
DEGREE_PER_STEP = 1.08  # degrees

# Function to calculate steps for each wheel
def calculate_steps(vector_components):
    x, y = vector_components
    magnitude = math.sqrt(x**2 + y**2)  # Calculate magnitude of vector

    # Calculate angle of rotation for the robot
    if x == 0:
        if y > 0:
            angle = 90
        else:
            angle = -90
    else:
        angle = math.degrees(math.atan(y / x))  # Calculate angle using arctan

    # Calculate the distance traveled by the robot
    distance = magnitude * WHEEL_RADIUS

    # Calculate the arc length for turning
    arc_length = math.radians(abs(angle)) * WHEEL_RADIUS

    # Calculate steps for each wheel for forward motion
    forward_steps = int(round((distance / (2 * math.pi * WHEEL_RADIUS)) * MOTOR_RESOLUTION))

    # Calculate steps for each wheel for turning
    turn_steps = int(round((arc_length / (2 * math.pi * WHEEL_RADIUS)) * MOTOR_RESOLUTION))

    # Assign steps to left and right wheels based on the direction of turn
    if angle >= 0:
        left_steps = forward_steps - turn_steps
        right_steps = forward_steps + turn_steps
    else:
        left_steps = forward_steps + turn_steps
        right_steps = forward_steps - turn_steps

    return left_steps, right_steps

# Example vector components
vector_components = (1108, 2688)

# Calculate steps for each wheel
left_steps, right_steps = calculate_steps(vector_components)
print("Steps for left wheel:", left_steps)
print("Steps for right wheel:", right_steps)
