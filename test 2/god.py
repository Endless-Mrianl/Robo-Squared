import requests
import time

# Define the URL
url = "http://192.168.143.85"

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print("Successfully accessed the URL.")
    
    # Check if the response contains the required buttons
    if 'Click <a href="/H">' in response.text and 'Click <a href="/L">' in response.text:
        # Construct URLs for the buttons
        on_button_url = url + "/H"
        off_button_url = url + "/L"

        # Send requests to turn the LED on and off
        requests.get(on_button_url)
        print("Turned the LED on pin 5 on.")
        
        # Wait for 10 seconds
        time.sleep(5)
        
        requests.get(off_button_url)
        print("Turned the LED on pin 5 off.")
    else:
        print("Failed to find the on or off button.")
else:
    print("Failed to access the URL. Status code:", response.status_code)
