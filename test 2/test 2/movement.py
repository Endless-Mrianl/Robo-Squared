import math
from machine import Pin, PWM

# Assuming pins for controlling the A4988 drivers are connected to ESP32 pins
# Adjust these pin numbers based on your hardware connections
LEFT_MOTOR_STEP_PIN = 12
LEFT_MOTOR_DIR_PIN = 14
RIGHT_MOTOR_STEP_PIN = 13
RIGHT_MOTOR_DIR_PIN = 15

# Initialize PWM pins
left_motor_step = Pin(LEFT_MOTOR_STEP_PIN, Pin.OUT)
left_motor_dir = Pin(LEFT_MOTOR_DIR_PIN, Pin.OUT)
right_motor_step = Pin(RIGHT_MOTOR_STEP_PIN, Pin.OUT)
right_motor_dir = Pin(RIGHT_MOTOR_DIR_PIN, Pin.OUT)

def calculate_wheel_speeds(x, y, magnitude):
    # Calculate angle of the vector
    angle = math.atan2(y, x)
    
    # Calculate percentage of maximum speed
    speed_percentage = magnitude / max_speed
    
    # Calculate speeds for left and right wheels
    left_speed = speed_percentage * math.cos(angle)
    right_speed = speed_percentage * math.sin(angle)
    
    return left_speed, right_speed

# Assuming max possible speed of the wheels
max_speed = 1000  # Adjust this based on your robot's maximum speed

# Example vector components and magnitude
x = 1108
y = 2688
magnitude = 2907.4057164420656

# Calculate wheel speeds
left_speed, right_speed = calculate_wheel_speeds(x, y, magnitude)

# Set direction pins
if left_speed >= 0:
    left_motor_dir.value(0)  # Set direction forward
else:
    left_motor_dir.value(1)  # Set direction backward

if right_speed >= 0:
    right_motor_dir.value(0)  # Set direction forward
else:
    right_motor_dir.value(1)  # Set direction backward

# Set step pins (assuming step frequency control is handled externally)
left_motor_step.value(1)
right_motor_step.value(1)
