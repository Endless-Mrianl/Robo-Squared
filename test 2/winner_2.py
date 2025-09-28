import requests
import time

# Define the URL
url = "http://192.168.143.85"

# Function to read the time value from the step.txt file for the specified wheel
def get_wheel_time(wheel):
    with open("step.txt", "r") as file:
        for line in file:
            if line.startswith(wheel + " wheel time:"):
                return float(line.split(":")[1].strip())

# Button mappings with URL suffixes
button_mapping = {
    "/H": "MOVE MOTOR 1 DIRECTION 1",
    "/L": "MOVE MOTOR 1 DIRECTION 2",
    "/J": "MOVE MOTOR 2 DIRECTION 1",
    "/K": "MOVE MOTOR 2 DIRECTION 2"
}

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print("Successfully accessed the URL.")

    # Infinite loop to continuously read and process time values
    while True:
        # Read the time value for the left wheel
        left_wheel_time = get_wheel_time("Left")
        print("Left wheel time:", left_wheel_time)

        # Read the time value for the right wheel
        right_wheel_time = get_wheel_time("Right")
        print("Right wheel time:", right_wheel_time)

        # Click the button to move motor 1 in direction 1
        left_button_url_suffix = "/H"
        left_button_text = button_mapping[left_button_url_suffix]
        left_button_url = url + left_button_url_suffix

        # Send request to click the left wheel button
        requests.get(left_button_url)
        print(f"Clicked {left_button_text} button for left wheel.")

        # Click the button to move motor 2 in direction 1
        right_button_url_suffix = "/J"
        right_button_text = button_mapping[right_button_url_suffix]
        right_button_url = url + right_button_url_suffix

        # Send request to click the right wheel button
        requests.get(right_button_url)
        print(f"Clicked {right_button_text} button for right wheel.")

        # Wait for the specified time for both wheels
        time.sleep(max(left_wheel_time, right_wheel_time))

        # Stop the motors by clicking the reset button for both wheels
        reset_url_suffix = "/R"
        reset_url = url + reset_url_suffix
        requests.get(reset_url)
        print("Clicked RESET button to stop the motors.")

        # Wait for a short delay
        time.sleep(1)
else:
    print("Failed to access the URL. Status code:", response.status_code)
