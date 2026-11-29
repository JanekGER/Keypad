const int ledPIN = 25;
const int buttonPIN = 27;
bool isPressed = false;

void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  pinMode(ledPIN, OUTPUT);
  pinMode(buttonPIN, INPUT_PULLUP);
}

void loop() {
  // put your main code here, to run repeatedly:

  if (Serial.available()){
    String befehl = Serial.readStringUntil('\n');
    befehl.trim();
    if(befehl == "WHO?"){
      Serial.println("DEVICE:JaneksKeypad");
    }
  }


  bool gedrueckt = (digitalRead(buttonPIN) == LOW);

  if (gedrueckt && !isPressed){
    Serial.println("1");
    isPressed = true;
    digitalWrite(ledPIN, HIGH);
    delay(30);
  }
  else if(!gedrueckt && isPressed){
    Serial.println("0");
    isPressed = false;
    digitalWrite(ledPIN, LOW);
    delay(30);
  }
}
