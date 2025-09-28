// A4988 driver side code
#include <Wire.h>

void setup() {
  Serial.begin(9600); // Initialize serial communication
}

void loop() {
  if (Serial.available() > 0) {
    // Read data from serial
    String data = Serial.readStringUntil('\n');
    float vectorX, vectorY, magnitude;

    // Parse the received data
    sscanf(data.c_str(), "%f,%f,%f", &vectorX, &vectorY, &magnitude);

    // Process vector data and control motor movements
    // Example: move motors based on vector and magnitude
    // You need to implement this part based on your specific requirements
    // and the hardware setup connected to the A4988 driver
  }
}
