// ESP32 side code
#include <Wire.h>

void setup() {
  Serial.begin(9600); // Initialize serial communication
}

void loop() {
  // Example vector data (replace this with your actual vector data)
  float vectorX = 0.5;
  float vectorY = 0.5;
  float magnitude = 100;

  // Send vector and magnitude data over serial
  Serial.print(vectorX);
  Serial.print(",");
  Serial.print(vectorY);
  Serial.print(",");
  Serial.println(magnitude);

  delay(1000); // Delay for stability
}
