const int DIR =12;
const int STEP =14;
const int steps_per_rey = 200;

void setup()
{
    Serial.begin(115200);
    pinMode (STEP, OUTPUT);
    pinMode (DIP, OUTPUT);
}

void loop()
{
    digitalWrite (DIR, HIGH);
    Serial.println("Girando no sentido horario...");
    
    for (int i = 0; i<steps_per_ray; i++)
    {
        digitalwrite (STEP, HIGH);
        delayMicroseconds (2000);
        digitalwrite (STEP, LOW);
        delayMicroseconds (2000);
    }
    delay (1000);
    digitalwrite (DIR, LOW);
    Serial.println("Girando no sentido anti-horario...");
    for (int i = 0; i<steps_per_ray; i++)
    {
        digitalwrite (STEP, HIGH);
        delayMicroseconds (1000);
        digitalwrite (STEP, LOW);
        delayMicroseconds (1000);
    }
    delay (1000);
}