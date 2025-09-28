import requests
import time

# Define the URL
url = "http://192.168.143.85"

# Button mappings with timing values
button_mapping = {
    "/H": "MOVE MOTOR 1 DIRECTION 1",
    "/L": "MOVE MOTOR 1 DIRECTION 2",
    "/J": "MOVE MOTOR 2 IN DIRECTION 1",
    "/K": "MOVE MOTOR 2 IN DIRECTION 2",
    "/M": "MOTOR 2 IN DIRECTION 1",
    "/N": "MOTOR 2 IN DIRECTION 2",
    "/E": "ELCTROMAGNET",
    "/R": "RESET"
}

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print("Successfully accessed the URL.")

    # Iterate over the button mappings
    for button_url_suffix, button_text in button_mapping.items():
        # Check if the "here" text is present in the response
        if f'Click <a href="{button_url_suffix}">here</a>' in response.text:
            # Print the actual button text found
            print(f"Found {button_text} button.")

            # Construct the button URL
            button_url = url + button_url_suffix

            # Send request to click the button
            requests.get(button_url)
            print(f"Clicked {button_text} button.")

            # Wait for a short delay
            time.sleep(1)
        else:
            print(f"Failed to find {button_text} button.")
else:
    print("Failed to access the URL. Status code:", response.status_code)
