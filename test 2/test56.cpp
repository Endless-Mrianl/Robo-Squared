#include <WiFi.h>
 
const char* ssid = "ftth";
const char* password =  "12345678";
 
const uint16_t port = 8000;
const char * host = "192.168.1.8";

 
void setup()
{
 
  Serial.begin(115200);
 
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.println("...");
  }
 
  Serial.print("WiFi connected with IP: ");
  Serial.println(WiFi.localIP());
 
}
 
void loop()
{
    WiFiClient client;
 
    if (!client.connect(host, port)) {
 
        Serial.println("Connection to host failed");
 
        delay(1000);
        return;
    }

    else {
       Serial.println("Connected to server successful!");
        char c = client.read();
        Serial.print(c);
        Serial.println(c);
}

 
   
 
    delay(100);
}