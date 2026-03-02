const int xPin1 = A0, yPin1 = A1, btnPin1 = 7;
const int xPin2 = A2, yPin2 = A3, btnPin2 = 8;

const int dt = 100; // ms entre lecturas

const int THRESHOLD_LOW  = 300;
const int THRESHOLD_HIGH = 700;


String getDirection(int x, int y) {
  if (x < THRESHOLD_LOW)  return "LEFT";
  if (x > THRESHOLD_HIGH) return "RIGHT";
  if (y < THRESHOLD_LOW)  return "UP";
  if (y > THRESHOLD_HIGH) return "DOWN";
  return "NONE";
}

void setup() {
  pinMode(btnPin1, INPUT_PULLUP);
  pinMode(btnPin2, INPUT_PULLUP);
  Serial.begin(9600);
}

void loop() {
  String dir1 = getDirection(analogRead(xPin1), analogRead(yPin1));
  String dir2 = getDirection(analogRead(xPin2), analogRead(yPin2));

  int btn1 = digitalRead(btnPin1) == LOW ? 1 : 0;
  int btn2 = digitalRead(btnPin2) == LOW ? 1 : 0;

  Serial.print("J1:"); Serial.print(dir1);
  Serial.print(",BTN1:"); Serial.print(btn1);
  Serial.print("|J2:"); Serial.print(dir2);
  Serial.print(",BTN2:"); Serial.println(btn2);

  delay(dt);
}