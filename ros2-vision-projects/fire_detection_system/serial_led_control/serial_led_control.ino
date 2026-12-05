const int ledPin = 13;
char data;
void setup() {
  pinMode(ledPin,OUTPUT);
  Serial.begin(9600);
  // put your setup code here, to run once:

}

void loop() {
  if (Serial.available()){
    data = Serial.read();
    if (data =='1'){
      digitalWrite(ledPin,HIGH);
    }
    
    else if (data == '0'){
      digitalWrite(ledPin,LOW);
    }
  }
  // put your main code here, to run repeatedly:

}
