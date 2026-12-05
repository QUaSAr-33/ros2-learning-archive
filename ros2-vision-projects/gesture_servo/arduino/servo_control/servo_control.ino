#include <Servo.h>

// Create servo object
Servo trackingServo;

// Pin definitions
const int SERVO_PIN = 9;    // Connect servo signal wire to pin 9
const int LED_PIN = 13;     // Built-in LED for debug
const int STATUS_PIN = 12;  // External LED for servo movement (optional)

// Variables for serial reading
String inputString = "";      // String to hold incoming data
bool stringComplete = false;  // Whether the string is complete

// Servo parameters
const int MIN_ANGLE = 0;
const int MAX_ANGLE = 180;
const int CENTER_ANGLE = 90;

// For tracking servo movement
int currentAngle = CENTER_ANGLE;
unsigned long lastMoveTime = 0;

void setup() {
  // Initialize pins
  pinMode(LED_PIN, OUTPUT);
  pinMode(STATUS_PIN, OUTPUT);
  
  // Initialize serial communication
  Serial.begin(115200);  // Match the baud rate set in ROS node
  inputString.reserve(200);  // Reserve space for serial buffer
  
  // Blink LED to show we're starting up
  for(int i=0; i<3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
    delay(100);
  }
  
  // Attach servo to pin
  trackingServo.attach(SERVO_PIN);
  
  // Center the servo initially
  trackingServo.write(CENTER_ANGLE);
  currentAngle = CENTER_ANGLE;
  delay(1000);  // Give servo time to reach position
  
  // Show we're ready
  digitalWrite(LED_PIN, HIGH);
  Serial.println("Arduino ready for servo control!");
}

void loop() {
  // Blink LED to show we're running
  if (millis() - lastMoveTime > 1000) {
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
    lastMoveTime = millis();
  }
  
  // Process complete messages
  if (stringComplete) {
    // Flash status LED to show we got a message
    digitalWrite(STATUS_PIN, HIGH);
    
    // Message format: "s90\n" where 90 is the angle
    if (inputString.length() > 1 && inputString[0] == 's') {
      // Extract the number after 's'
      String angleStr = inputString.substring(1);
      int angle = angleStr.toInt();
      
      // Debug: show what we received
      Serial.print("Received raw command: ");
      Serial.println(inputString);
      Serial.print("Parsed angle: ");
      Serial.println(angle);
      
      // Constrain angle to valid range
      angle = constrain(angle, MIN_ANGLE, MAX_ANGLE);
      
      // Only move if angle has changed
      if (angle != currentAngle) {
        currentAngle = angle;
        trackingServo.write(angle);
        Serial.print("Moving to angle: ");
        Serial.println(angle);
      } else {
        Serial.println("Angle unchanged, skipping move");
      }
    } else {
      Serial.print("Invalid command received: ");
      Serial.println(inputString);
    }
    
    // Clear the string for next message
    inputString = "";
    stringComplete = false;
    
    // Turn off status LED after processing
    digitalWrite(STATUS_PIN, LOW);
  }
}

// SerialEvent occurs whenever new data comes in the hardware serial RX
void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    
    // Add character to input string
    if (inChar != '\n') {
      inputString += inChar;
    }
    // If newline, set a flag so the main loop can process the message
    else {
      stringComplete = true;
    }
  }
}