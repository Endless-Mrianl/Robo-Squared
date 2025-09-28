import serial
import time

# Define serial port for communication with ESP32 (change this according to your setup)
esp32_serial = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)  # Change the port name as per your system

# Function to read analog value from text file
def read_analog_from_file(file_path):
    with open(file_path, 'r') as file:
        analog_value = file.readline().strip()
    return analog_value

# Path to the text file containing the analog value
file_path = 'analog_value.txt'

while True:
    # Read analog value from file
    analog_value = read_analog_from_file(file_path)

    # Send analog value to ESP32 via UART
    esp32_serial.write(analog_value.encode())

    # Read analog value from ESP32 via UART
    received_value = esp32_serial.readline().strip().decode()

    # Print received analog value
    print("Received analog value from ESP32:", received_value)

    # Wait for some time before reading the analog signal again
    time.sleep(1)
