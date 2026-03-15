char command;
void setup() {
  Serial.begin(9600);
  pinMode(2, OUTPUT); // Left Red LED
  pinMode(3, OUTPUT); // Right Blue
}

void loop() {
  if (Serial.available()) {
    command = Serial.read();
    if (command == 'L') {
      digitalWrite(2, HIGH);
      digitalWrite(3, LOW);
    } else if (command == 'R') {
      digitalWrite(2, LOW);
      digitalWrite(3, HIGH);
    } else {
      digitalWrite(2, LOW);
      digitalWrite(3, LOW);
    }
  }
}
