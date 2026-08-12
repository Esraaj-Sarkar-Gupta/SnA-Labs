const int ANALOG_PIN = A0;
const int LED_PIN = LED_BUILTIN; // Built-in LED on pin 13
const float V_REF = 5.0;         // Default Uno reference voltage (5.0V)

// --- Optional: Voltage Divider Calibration ---
// float R1 = 10000.0; // Resistor between Vin and A0 (in Ohms)
// float R2 = 10000.0; // Resistor between A0 and GND (in Ohms)

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  // Turn LED on to signal measurement start
  digitalWrite(LED_PIN, HIGH);

  int rawADC = analogRead(ANALOG_PIN);
  float voltageA0 = (rawADC * V_REF) / 1023.0;

  // float realVin = voltageA0 * (R1 + R2) / R2;

  Serial.print("Raw ADC: ");
  Serial.print(rawADC);
  Serial.print("\t| Voltage at A0: ");
  Serial.print(voltageA0, 3);
  Serial.println(" V");

  // Serial.print("\t| Actual Vin: ");
  // Serial.print(realVin, 3);
  // Serial.println(" V");

  delay(100); // Hold LED high briefly so the pulse is clearly visible
  digitalWrite(LED_PIN, LOW);

  delay(1000); // Wait out the rest of the 500ms interval
}