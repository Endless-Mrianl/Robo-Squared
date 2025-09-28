import requests
import time

# Define the URL
url = "http://192.168.143.85"

# Function to read the time value from the step.txt file
def get_left_wheel_time():
    with open("step.txt", "r") as file:
        for line in file:
            if line.startswith("Left wheel time:"):
                return float(line.split(":")[1].strip())

# Button mappings with URL suffixes
button_mapping = {
    "/H": "MOVE MOTOR 1 DIRECTION 1",
    "/L": "MOVE MOTOR 1 DIRECTION 2",
    "/X": "MOVE MOTOR 2 DIRECTION 1"  # New entry for MOTOR 2 IN DIRECTION 1
}

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print("Successfully accessed the URL.")

    # Infinite loop to continuously read and process time values
    while True:
        # Read the time value for the left wheel
        left_wheel_time = get_left_wheel_time()
        print("Left wheel time:", left_wheel_time)

        # Click the button to move motor 2 in direction 1
        button_url_suffix = "/X"  # Use the new mapping for MOTOR 2 IN DIRECTION 1
        button_text = button_mapping[button_url_suffix]
        button_url = url + button_url_suffix

        # Send request to click the button
        requests.get(button_url)
        print(f"Clicked {button_text} button.")

        # Wait for the specified time
        time.sleep(left_wheel_time)

        # Stop the motor by clicking the reset button
        reset_url_suffix = "/R"
        reset_url = url + reset_url_suffix
        requests.get(reset_url)
        print("Clicked RESET button to stop the motor.")

        # Wait for a short delay
        time.sleep(1)
else:
    print("Failed to access the URL. Status code:", response.status_code)
