/*
  Hybrid Traffic Management System - Sensor Module
  ------------------------------------------------
  Academic Demo Code (PCL Project)

  Sensors Used:
  1. IR Sensor (Vehicle Detection)
  2. Ultrasonic Sensor HC-SR04 (Traffic Density)
  3. RCWL-0516 Radar Sensor (Speed Detection - Presence Based)
  4. LED Traffic Signal Simulation

  Controller:
  - NodeMCU ESP8266

  NOTE:
  - This code outputs sensor data via Serial
  - Used with simulated inputs on public dashboard
*/

#define IR_SENSOR D5
#define TRIG_PIN D6
#define ECHO_PIN D7
#define RADAR_PIN D8

#define RED_LED D1
#define YELLOW_LED D2
#define GREEN_LED D3

long duration;
float distanceCm;
int vehicleCount = 0;

void setup() {
  Serial.begin(9600);

  pinMode(IR_SENSOR, INPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(RADAR_PIN, INPUT);

  pinMode(RED_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(GREEN_LED, OUTPUT);

  digitalWrite(RED_LED, HIGH);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(GREEN_LED, LOW);

  Serial.println("Traffic Sensor System Initialized");
}

void loop() {
  /* -------------------------------
     IR SENSOR - VEHICLE COUNT
  --------------------------------*/
  if (digitalRead(IR_SENSOR) == LOW) {
    vehicleCount++;
    Serial.print("Vehicle Detected | Count: ");
    Serial.println(vehicleCount);
    delay(800);  // debounce
  }

  /* -------------------------------
     ULTRASONIC SENSOR - DENSITY
  --------------------------------*/
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  duration = pulseIn(ECHO_PIN, HIGH);
  distanceCm = duration * 0.034 / 2;

  Serial.print("Distance(cm): ");
  Serial.println(distanceCm);

  /* -------------------------------
     RADAR SENSOR - SPEED PRESENCE
     (RCWL gives motion detection,
      speed estimated in software)
  --------------------------------*/
  int radarState = digitalRead(RADAR_PIN);
  if (radarState == HIGH) {
    Serial.println("Radar Motion Detected | Vehicle Speed Event");
  }

  /* -------------------------------
     TRAFFIC SIGNAL LOGIC
  --------------------------------*/
  if (distanceCm < 15 || vehicleCount > 10) {
    // High traffic
    digitalWrite(RED_LED, HIGH);
    digitalWrite(YELLOW_LED, LOW);
    digitalWrite(GREEN_LED, LOW);
    Serial.println("Signal: RED (High Traffic)");
  } 
  else {
    // Normal traffic
    digitalWrite(RED_LED, LOW);
    digitalWrite(YELLOW_LED, LOW);
    digitalWrite(GREEN_LED, HIGH);
    Serial.println("Signal: GREEN (Normal Traffic)");
  }

  Serial.println("----------------------------------");
  delay(2000);
}