from helpers import part, CHIP, MODULE, numbered

PACKS = []

# ---------------------------------------------------------------- Microcontrollers
pico_left = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7", "GP8", "GP9", "GND", "GP10", "GP11", "GP12", "GP13", "GND", "GP14", "GP15"]
pico_right = ["GP16", "GP17", "GND", "GP18", "GP19", "GP20", "GP21", "GND", "GP22", "RUN", "GP26", "GP27", "AGND", "GP28", "ADC_VREF", "3V3", "3V3_EN", "GND", "VSYS", "VBUS"]
pico_names = numbered(pico_left + pico_right)
pico_notes = {"GND": "Ground.", "GP": "General-purpose pin: digital in/out, PWM; 3.3V only.", "RUN": "Pull low to reset.", "AGND": "Analog ground.",
              "ADC_VREF": "Analog reference.", "3V3": "3.3V out, up to about 300 mA.", "3V3_EN": "Pull low to turn off the 3.3V supply.",
              "VSYS": "Main power in, 1.8–5.5V.", "VBUS": "5V from USB."}
def pico_note(n):
    for k in ["ADC_VREF", "3V3_EN", "3V3", "VSYS", "VBUS", "AGND", "RUN"]:
        if n == k: return pico_notes[k]
    if n.startswith("GND"): return "Ground."
    if n in ("GP26", "GP27", "GP28"): return "General-purpose pin, also analog input (ADC); 3.3V only."
    return pico_notes["GP"]

atmega = ["RESET", "PD0", "PD1", "PD2", "PD3", "PD4", "VCC", "GND", "XTAL1", "XTAL2", "PD5", "PD6", "PD7", "PB0",
          "PB1", "PB2", "PB3", "PB4", "PB5", "AVCC", "AREF", "GND2", "PC0", "PC1", "PC2", "PC3", "PC4", "PC5"]
atmega_notes = {"RESET": "Pin 1. Reset; 10kΩ to VCC.", "VCC": "Pin 7. Power, 1.8–5.5V.", "GND": "Pin 8. Ground.", "XTAL1": "Pin 9. Crystal (16MHz) with 22pF to ground.",
                "XTAL2": "Pin 10. Crystal's other leg, with 22pF to ground.", "AVCC": "Pin 20. Analog power; join to VCC.", "AREF": "Pin 21. Analog reference; 100nF to ground.",
                "GND2": "Pin 22. Ground.", "PD0": "Arduino D0 (RX).", "PD1": "Arduino D1 (TX).", "PB3": "Arduino D11 (MOSI).", "PB4": "Arduino D12 (MISO).", "PB5": "Arduino D13 (SCK)."}
def atmega_note(n):
    if n in atmega_notes: return atmega_notes[n]
    port, bit = n[1], int(n[2])
    return {"D": f"Arduino D{bit}.", "B": f"Arduino D{8 + bit}.", "C": f"Arduino A{bit} (analog in)."}[port]

esp_left = ["EN", "VP", "VN", "D34", "D35", "D32", "D33", "D25", "D26", "D27", "D14", "D12", "D13", "GND", "VIN"]
esp_right = ["D23", "D22", "TX0", "RX0", "D21", "D19", "D18", "D5", "TX2", "RX2", "D4", "D2", "D15", "GND2", "3V3"]
def esp_note(n):
    return {"EN": "Reset (enable). Pulled up on the board.", "VP": "GPIO36, input only, analog.", "VN": "GPIO39, input only, analog.",
            "D34": "GPIO34, input only, analog.", "D35": "GPIO35, input only, analog.", "GND": "Ground.", "GND2": "Ground.",
            "VIN": "5V in (or from USB).", "3V3": "3.3V out from the board's regulator.", "TX0": "Serial TX to the USB chip.", "RX0": "Serial RX from the USB chip.",
            "D21": "GPIO21, I²C SDA by default.", "D22": "GPIO22, I²C SCL by default.", "D2": "GPIO2, the onboard LED on many boards.",
            "D12": "GPIO12. Must be low at start-up; avoid pulling it high.", "TX2": "GPIO17, serial 2 TX.", "RX2": "GPIO16, serial 2 RX."}.get(n, f"GPIO{n[1:]}: digital in/out, PWM; 3.3V only.")

PACKS.append({
    "id": "microcontrollers", "name": "Microcontrollers", "icon": "cpu", "version": 1,
    "summary": "Raspberry Pi Pico, ESP32 and ESP-01 boards, a bare ATmega328P chip and an ATtiny, for projects a Nano doesn't fit.",
    "parts": [
        part("microcontrollers:pico", "Raspberry Pi Pico", "U", "A fast, cheap microcontroller board with 26 usable pins.",
             "The Pico runs code you write in MicroPython, C or the Arduino tools. Its pins work at 3.3V; three of them can read analog voltages. Power it from USB or 1.8–5.5V on VSYS.",
             [(n, pico_note(n)) for n in pico_names], layout="chip", gap=7, value="Pico", maker="Raspberry Pi", pn="SC0915",
             uses=["Projects that need speed or many pins", "LED strips and displays", "USB gadgets like keyboards"],
             mistakes=["Feeding 5V into a GP pin", "Drawing more than a few mA from a pin without a transistor"],
             choosing="Pico W adds Wi-Fi and has the same pins. Rows are 0.7 in apart.", polarity="Pin 1 (GP0) is next to the USB socket, marked with a square pad."),
        part("microcontrollers:esp32-devkit", "ESP32 DevKit (30-pin)", "U", "A microcontroller board with Wi-Fi and Bluetooth.",
             "The ESP32 has Wi-Fi and Bluetooth built in, plenty of speed and memory, and many pins that can read analog voltages or make PWM. Its pins are 3.3V.",
             [(n, esp_note(n)) for n in esp_left + esp_right], layout="twoRows", gap=10, value="ESP32 DevKit V1", maker="Espressif", pn="ESP32-WROOM-32",
             uses=["Wi-Fi sensors and switches", "Bluetooth remotes", "Home automation"],
             mistakes=["5V into a GPIO pin", "Using GPIO 34–39 as outputs (they're inputs only)", "Using GPIO 6–11, which run the flash memory"],
             choosing=MODULE + " Row spacing differs too (0.9–1.0 in); measure yours."),
        part("microcontrollers:esp01", "ESP-01 Wi-Fi module", "U", "A tiny Wi-Fi board with two spare pins.",
             "The ESP-01 is an ESP8266 chip with Wi-Fi on a small board. It can run its own code or add Wi-Fi to an Arduino over serial. It needs a solid 3.3V supply.",
             [("TX", "Serial out (GPIO1)."), ("EN", "Enable; pull to 3.3V."), ("RST", "Reset; pull to 3.3V."), ("VCC", "3.3V only, up to 300 mA."),
              ("GND", "Ground."), ("GPIO2", "Spare pin; must be high at start-up."), ("GPIO0", "Low at start-up to load new code."), ("RX", "Serial in (GPIO3). 3.3V only.")],
             layout="twoRows", gap=1, value="ESP-01", maker="Ai-Thinker", pn="ESP-01",
             uses=["Adding Wi-Fi to an Arduino", "Tiny Wi-Fi switches"], mistakes=["Powering it from an Arduino's 3.3V pin, which can't supply enough current", "5V on RX"],
             choosing="Add a 3.3V regulator and a 100µF capacitor nearby."),
        part("microcontrollers:atmega328p", "ATmega328P chip", "U", "The chip inside an Arduino Uno, on its own.",
             "With a 16MHz crystal and a few parts, an ATmega328P runs Arduino code on your own board, using less space and power than a full Arduino.",
             [(n, atmega_note(n)) for n in atmega], layout="chip", gap=3, value="ATmega328P-PU", maker="Microchip", pn="ATMEGA328P-PU",
             uses=["Making a finished project from an Arduino prototype", "Low-power battery projects"],
             mistakes=["Forgetting the 10kΩ pull-up on RESET", "Leaving AVCC unconnected", "No 100nF capacitor between VCC and GND"],
             choosing="Buy one with the Arduino bootloader already loaded, or load it with an Arduino as ISP.", polarity=CHIP),
        part("microcontrollers:attiny84", "ATtiny84 chip", "U", "A small 14-pin microcontroller.",
             "The ATtiny84 has 11 usable pins and runs Arduino code. It's a step up from the 8-pin ATtiny85 when you need a few more pins.",
             [("VCC", "Pin 1. Power, 1.8–5.5V."), ("PB0", "Pin 2. I/O."), ("PB1", "Pin 3. I/O."), ("PB3", "Pin 4. Reset; 10kΩ to VCC."), ("PB2", "Pin 5. I/O, PWM."),
              ("PA7", "Pin 6. I/O, analog, PWM."), ("PA6", "Pin 7. I/O, analog, PWM, MOSI."), ("PA5", "Pin 8. I/O, analog, PWM, MISO."), ("PA4", "Pin 9. I/O, analog, SCK."),
              ("PA3", "Pin 10. I/O, analog."), ("PA2", "Pin 11. I/O, analog."), ("PA1", "Pin 12. I/O, analog."), ("PA0", "Pin 13. I/O, analog."), ("GND", "Pin 14. Ground.")],
             layout="chip", value="ATtiny84A", maker="Microchip", pn="ATTINY84A-PU",
             uses=["Small gadgets that need more pins than an ATtiny85"], mistakes=["No 100nF capacitor across power"], choosing="Needs a programmer to load code.", polarity=CHIP),
    ],
})

# ---------------------------------------------------------------- Logic chips
def gate_pins(a_name="A", b=True):
    if b:
        names = ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]
    else:
        names = ["1A", "1Y", "2A", "2Y", "3A", "3Y", "GND", "4Y", "4A", "5Y", "5A", "6Y", "6A", "VCC"]
    def note(n):
        if n == "GND": return "Pin 7. Ground."
        if n == "VCC": return "Pin 14. Power, 2–6V."
        return f"Gate {n[0]} {'output' if n[1] == 'Y' else 'input ' + n[1]}."
    return [(n, note(n)) for n in names]

def gate(pid, name, pn, summary, how, uses, b=True):
    return part(f"logic:{pid}", name, "U", summary, how, gate_pins(b=b), layout="chip", value=pn, pn=pn, maker="Texas Instruments",
                uses=uses, mistakes=["Leaving unused inputs floating; tie them to GND or VCC", "No 100nF capacitor across VCC and GND"],
                choosing="74HC parts run on 2–6V. 74HCT parts accept 5V inputs from older logic.", polarity=CHIP)

PACKS.append({
    "id": "logic", "name": "Logic chips", "icon": "memorychip", "version": 1,
    "summary": "74HC gates, a decoder, a multiplexer, shift and counter chips: building blocks for logic without code.",
    "parts": [
        gate("74hc04", "Inverters (6 × NOT)", "SN74HC04N", "Six gates that flip high to low and low to high.", "Each output (Y) is the opposite of its input (A).", ["Flipping a signal", "Simple oscillators with a resistor and capacitor"], b=False),
        gate("74hc14", "Schmitt inverters (6 ×)", "SN74HC14N", "Inverters that clean up slow or noisy signals.", "Like a normal inverter, but it switches at different levels going up and down, so noisy or slow signals give clean edges.", ["Debouncing buttons", "Cleaning up sensor signals", "RC oscillators"], b=False),
        gate("74hc08", "AND gates (4 ×)", "SN74HC08N", "Output is high only when both inputs are high.", "Each gate's output (Y) is high when input A and input B are both high.", ["Enabling a signal only when two conditions are met"]),
        gate("74hc32", "OR gates (4 ×)", "SN74HC32N", "Output is high when either input is high.", "Each gate's output (Y) is high if A or B (or both) is high.", ["Combining two triggers into one"]),
        gate("74hc86", "XOR gates (4 ×)", "SN74HC86N", "Output is high when the inputs differ.", "Each gate's output (Y) is high when exactly one of A and B is high.", ["Comparing two signals", "Controllable inverters"]),
        part("logic:74hc138", "3-to-8 decoder", "U", "Turns a 3-bit number into one of 8 outputs.", "Set A0–A2 to a number from 0 to 7 and that output goes low while the rest stay high (when enabled).",
             [("A0", "Pin 1. Address bit 0."), ("A1", "Pin 2. Address bit 1."), ("A2", "Pin 3. Address bit 2."), ("E1", "Pin 4. Enable, active low: tie to GND."), ("E2", "Pin 5. Enable, active low: tie to GND."),
              ("E3", "Pin 6. Enable, active high: tie to VCC."), ("Y7", "Pin 7. Output 7 (low when selected)."), ("GND", "Pin 8. Ground."), ("Y6", "Pin 9. Output 6."), ("Y5", "Pin 10. Output 5."),
              ("Y4", "Pin 11. Output 4."), ("Y3", "Pin 12. Output 3."), ("Y2", "Pin 13. Output 2."), ("Y1", "Pin 14. Output 1."), ("Y0", "Pin 15. Output 0."), ("VCC", "Pin 16. Power, 2–6V.")],
             layout="chip", value="74HC138", maker="Texas Instruments", pn="SN74HC138N", uses=["Choosing one of 8 chips or LEDs with 3 pins"], mistakes=["Leaving the enable pins floating"], polarity=CHIP),
        part("logic:74hc4051", "8-channel analog multiplexer", "U", "Connects one pin to any of 8, chosen by 3 select pins.", "Like a rotary switch you set electronically: S0–S2 choose which Y pin joins Z. Signals pass in both directions, analog or digital.",
             [("Y4", "Pin 1. Channel 4."), ("Y6", "Pin 2. Channel 6."), ("Z", "Pin 3. Common in/out, to the microcontroller."), ("Y7", "Pin 4. Channel 7."), ("Y5", "Pin 5. Channel 5."),
              ("E", "Pin 6. Enable, active low: tie to GND."), ("VEE", "Pin 7. Negative supply: tie to GND for normal use."), ("GND", "Pin 8. Ground."), ("S2", "Pin 9. Select bit 2."),
              ("S1", "Pin 10. Select bit 1."), ("S0", "Pin 11. Select bit 0."), ("Y3", "Pin 12. Channel 3."), ("Y0", "Pin 13. Channel 0."), ("Y1", "Pin 14. Channel 1."), ("Y2", "Pin 15. Channel 2."), ("VCC", "Pin 16. Power, 2–6V.")],
             layout="chip", value="74HC4051", maker="Texas Instruments", pn="CD74HC4051E", uses=["Reading 8 sensors or knobs with one analog pin"], mistakes=["Signals outside GND–VCC", "Leaving E floating"], polarity=CHIP),
        part("logic:74hc165", "Parallel-in shift register", "U", "Reads 8 inputs using 3 microcontroller pins.", "Load all 8 inputs at once with PL, then clock them out one by one on Q7. Chips can be chained for more inputs.",
             [("PL", "Pin 1. Load, active low."), ("CP", "Pin 2. Clock."), ("D4", "Pin 3. Input 4."), ("D5", "Pin 4. Input 5."), ("D6", "Pin 5. Input 6."), ("D7", "Pin 6. Input 7."),
              ("Q7N", "Pin 7. Inverted serial out; usually unused."), ("GND", "Pin 8. Ground."), ("Q7", "Pin 9. Serial out, to the microcontroller."), ("DS", "Pin 10. Serial in, from the next chip when chaining."),
              ("D0", "Pin 11. Input 0."), ("D1", "Pin 12. Input 1."), ("D2", "Pin 13. Input 2."), ("D3", "Pin 14. Input 3."), ("CE", "Pin 15. Clock enable, active low: tie to GND."), ("VCC", "Pin 16. Power, 2–6V.")],
             layout="chip", value="74HC165", maker="Texas Instruments", pn="SN74HC165N", uses=["Reading lots of buttons or switches"], mistakes=["Floating inputs: use pull-up or pull-down resistors"], polarity=CHIP),
        part("logic:cd4013", "Dual D flip-flop", "U", "Two one-bit memories that change on a clock edge.", "On each rising clock edge, Q copies D. Wire Q-bar back to D and it toggles on every clock, halving the frequency.",
             [("Q1", "Pin 1. Output 1."), ("Q1N", "Pin 2. Output 1, inverted."), ("CLK1", "Pin 3. Clock 1."), ("RST1", "Pin 4. Reset 1; tie to GND."), ("D1", "Pin 5. Data 1."), ("SET1", "Pin 6. Set 1; tie to GND."),
              ("GND", "Pin 7. Ground (VSS)."), ("SET2", "Pin 8. Set 2; tie to GND."), ("D2", "Pin 9. Data 2."), ("RST2", "Pin 10. Reset 2; tie to GND."), ("CLK2", "Pin 11. Clock 2."), ("Q2N", "Pin 12. Output 2, inverted."),
              ("Q2", "Pin 13. Output 2."), ("VCC", "Pin 14. Power, 3–15V (VDD).")],
             layout="chip", value="CD4013", maker="Texas Instruments", pn="CD4013BE", uses=["Push-on/push-off switches", "Dividing a frequency by 2"], mistakes=["Leaving SET and RST floating"], polarity=CHIP),
        part("logic:cd4060", "Counter with oscillator", "U", "A 14-stage counter with its own oscillator: long timers from one chip.", "Add a resistor and capacitor (or crystal) and it counts up by itself. Each output toggles at half the rate of the one before, so Q14 can be minutes or hours.",
             [("Q12", "Pin 1. Divide by 4096."), ("Q13", "Pin 2. Divide by 8192."), ("Q14", "Pin 3. Divide by 16384."), ("Q6", "Pin 4. Divide by 64."), ("Q5", "Pin 5. Divide by 32."), ("Q7", "Pin 6. Divide by 128."),
              ("Q4", "Pin 7. Divide by 16."), ("GND", "Pin 8. Ground (VSS)."), ("OUT1", "Pin 9. Oscillator out (to the capacitor)."), ("OUT2", "Pin 10. Oscillator out (to the timing resistor)."), ("IN", "Pin 11. Oscillator in."),
              ("RST", "Pin 12. Reset: high clears the count; tie to GND to run."), ("Q9", "Pin 13. Divide by 512."), ("Q8", "Pin 14. Divide by 256."), ("Q10", "Pin 15. Divide by 1024."), ("VCC", "Pin 16. Power, 3–15V (VDD).")],
             layout="chip", value="CD4060", maker="Texas Instruments", pn="CD4060BE", uses=["Long delays and timers", "Clock dividers from a 32.768kHz crystal"], mistakes=["Leaving RST floating"], polarity=CHIP),
    ],
})

# ---------------------------------------------------------------- Power
PACKS.append({
    "id": "power", "name": "Power", "icon": "bolt.batteryblock", "version": 2,
    "summary": "Battery holders, a lithium charger, regulators and power modules for running projects off batteries and adapters.",
    "parts": [
        part("power:tp4056", "Lithium charger module (TP4056)", "U", "Charges a single 3.7V lithium cell from USB.", "The TP4056 charges a lithium cell safely at up to 1A and stops when it's full. Versions with protection also cut off the battery if it runs too low or is shorted.",
             [("IN+", "5V in (also via its USB socket)."), ("IN−", "Ground in."), ("B+", "Battery +."), ("B−", "Battery −."), ("OUT+", "Output + to your circuit (protected versions)."), ("OUT−", "Output − to your circuit.")],
             value="TP4056", pn="TP4056", uses=["Rechargeable USB gadgets"], mistakes=["Using the version without protection with an unprotected cell", "Charging cells in parallel from one module without matching them"],
             choosing=MODULE, polarity="Battery + goes to B+. A reversed cell can destroy the module."),
        part("power:18650-holder", "18650 battery holder", "BT", "Holds one 18650 lithium cell.", "A clip for the common 18650 rechargeable lithium cell (3.7V nominal, 4.2V full).",
             [("+", "Positive end."), ("−", "Negative end (spring).")], pitch=30, value="3.7V", pn="Keystone 1042",
             uses=["Portable projects needing a lot of power"], mistakes=["Charging lithium cells without a proper charger", "Using cells without protection in a project that can short"],
             choosing="Use protected cells, or a charger module with protection.", polarity="The spring side is −."),
        part("power:aa2-holder", "2 × AA battery holder", "BT", "Holds two AA cells for 3V.", "Two AA cells in series give about 3V (2.4V for rechargeables).",
             [("+", "Positive lead, usually red."), ("−", "Negative lead, usually black.")], pitch=3, value="3V",
             uses=["Low-power 3V projects", "LED badges and toys"], mistakes=["Expecting 5V parts to run on 3V"], polarity="Red is +."),
        part("power:lm7812", "12V regulator (7812)", "U", "Gives a steady 12V from 14.5–35V.", "Like the 7805 but for 12V. It needs at least about 14.5V in, and turns the extra voltage into heat.",
             [("IN", "Input, 14.5–35V."), ("GND", "Ground."), ("OUT", "Steady 12V out.")], value="12V", maker="STMicroelectronics", pn="L7812CV",
             uses=["12V fans and relays from a 24V supply"], mistakes=["Too little input voltage", "No heatsink when dropping a lot of voltage"], choosing="Add 0.33µF on the input and 0.1µF on the output."),
        part("power:lm7905", "Negative 5V regulator (7905)", "U", "Gives a steady −5V for op-amp circuits.", "For circuits that need a negative supply. Its pin order differs from the 7805.",
             [("GND", "Pin 1. Ground."), ("IN", "Pin 2. Negative input, −7 to −35V."), ("OUT", "Pin 3. Steady −5V out.")], value="-5V", maker="STMicroelectronics", pn="L7905CV",
             uses=["Split ±5V supplies for audio and op-amps"], mistakes=["Assuming it has the same pin order as a 7805"], choosing="Add 2.2µF on the input and 1µF on the output."),
        part("power:mp1584", "Mini buck module (MP1584)", "PS", "A tiny, efficient step-down module, up to 3A.", "A switching regulator that steps a higher voltage down with little heat. Set the output with its trimmer before connecting anything.",
             [("IN+", "Input +, 4.5–28V."), ("GND", "Ground (shared)."), ("OUT+", "Output +."), ("GND2", "Ground (shared).")], pitch=2, value="5V", pn="MP1584EN",
             uses=["5V from a 12V car or solar battery"], mistakes=["Connecting before setting the output with a meter"], choosing=MODULE),
        part("power:xl6009", "Boost module (XL6009)", "PS", "Steps a voltage up, to as much as 35V.", "A switching boost converter that raises a lower voltage. Its input current is higher than its output current.",
             [("IN+", "Input +, 3–32V."), ("IN−", "Input −."), ("OUT+", "Output +."), ("OUT−", "Output −.")], pitch=2, value="12V", pn="XL6009",
             uses=["12V from a USB power bank", "Higher voltage for LED strings"], mistakes=["Asking for more output current than the input can supply"], choosing=MODULE),
        part("power:1n5408", "3A rectifier diode (1N5408)", "D", "A diode for higher currents than the 1N4007.", "Lets current through one way only, at up to 3A. Thicker legs need bigger holes.",
             [("A", "Anode."), ("K", "Cathode, the stripe.")], pitch=5, value="1N5408", pn="1N5408",
             uses=["Reverse-battery protection on motors and LED strips", "Flyback diodes for big relays and solenoids"], mistakes=["Fitting it backwards"], polarity="The stripe marks the cathode (K)."),
    ],
})

# ---------------------------------------------------------------- Sensors
PACKS.append({
    "id": "sensors", "name": "Sensors", "icon": "sensor", "version": 1,
    "summary": "Weather, light, distance, weight, current, temperature and touch sensors, mostly as easy breakout modules.",
    "parts": [
        part("sensors:bme280", "Weather sensor (BME280)", "S", "Measures temperature, humidity and air pressure.", "A precise sensor on a small board that talks over I²C. Air pressure also gives altitude.",
             [("VIN", "Power, 3.3V (some boards accept 5V)."), ("GND", "Ground."), ("SCL", "I²C clock."), ("SDA", "I²C data.")], value="BME280", maker="Bosch", pn="BME280",
             uses=["Weather stations", "Room monitors"], mistakes=["Buying a BMP280 (no humidity) by mistake", "5V on a 3.3V-only board"], choosing=MODULE),
        part("sensors:bh1750", "Light meter (BH1750)", "S", "Measures light level in lux.", "Gives a calibrated light reading over I²C, from darkness to bright sun.",
             [("VCC", "Power, 3–5V."), ("GND", "Ground."), ("SCL", "I²C clock."), ("SDA", "I²C data."), ("ADDR", "Address select: GND for 0x23.")], value="BH1750", maker="ROHM", pn="BH1750FVI",
             uses=["Automatic lights", "Plant light monitors"], mistakes=["Covering the sensor window"], choosing=MODULE),
        part("sensors:dht11", "Temperature & humidity (DHT11)", "S", "A cheap temperature and humidity sensor.", "Like the DHT22 but less accurate and slower. Reads over one data wire.",
             [("VCC", "Power, 3.3–5V."), ("DATA", "Data, with a 10kΩ pull-up."), ("NC", "Not connected."), ("GND", "Ground.")], value="DHT11", pn="DHT11",
             uses=["Simple indoor monitors"], mistakes=["Reading it more than once a second"], choosing="DHT22 is more accurate for a little more money."),
        part("sensors:vl53l0x", "Laser distance sensor (VL53L0X)", "S", "Measures distance up to about 2 m with a laser.", "A time-of-flight sensor that times a pulse of invisible laser light. Small and fast, and not fooled by soft materials like an ultrasonic sensor is.",
             [("VIN", "Power, 2.6–5V (with regulator)."), ("GND", "Ground."), ("SCL", "I²C clock."), ("SDA", "I²C data."), ("GPIO1", "Interrupt out, optional."), ("XSHUT", "Shutdown; pull low to turn off.")],
             value="VL53L0X", maker="STMicroelectronics", pn="VL53L0X", uses=["Robots", "Hand sensors and counters"], mistakes=["Leaving the protective film on"], choosing=MODULE),
        part("sensors:hx711", "Load cell amplifier (HX711)", "U", "Reads a load cell, to make a scale.", "Amplifies the tiny signal from a load cell (a bending metal bar with strain gauges) and sends a 24-bit reading to the microcontroller.",
             [("GND", "Ground."), ("DT", "Data out."), ("SCK", "Clock in."), ("VCC", "Power, 2.7–5V."), ("E+", "Load cell red wire (excitation +)."), ("E−", "Load cell black wire (excitation −)."),
              ("A−", "Load cell white wire (signal −)."), ("A+", "Load cell green wire (signal +).")], layout="twoRows", gap=6, value="HX711", pn="HX711",
             uses=["Kitchen and luggage scales", "Measuring force"], mistakes=["Swapped load cell wires (the reading goes the wrong way)"], choosing=MODULE),
        part("sensors:ina219", "Current & voltage sensor (INA219)", "S", "Measures current, voltage and power over I²C.", "Measures the current through a small built-in resistor on the high side, and the voltage there, up to 26V.",
             [("VCC", "Power, 3–5V."), ("GND", "Ground."), ("SCL", "I²C clock."), ("SDA", "I²C data."), ("VIN+", "From the supply."), ("VIN−", "To the load.")], value="INA219", maker="Texas Instruments", pn="INA219",
             uses=["Battery and solar monitors", "Measuring what a device uses"], mistakes=["Over 3.2A on the standard board", "Over 26V"], choosing=MODULE),
        part("sensors:max6675", "Thermocouple reader (MAX6675)", "U", "Reads a K-type thermocouple, up to 1000°C.", "Thermocouples measure very high temperatures. This board turns the thermocouple's tiny voltage into a reading over SPI.",
             [("GND", "Ground."), ("VCC", "Power, 3–5V."), ("SCK", "SPI clock."), ("CS", "Chip select."), ("SO", "Data out.")], value="MAX6675", maker="Analog Devices", pn="MAX6675",
             uses=["Kilns, smokers and 3D-printer hot ends"], mistakes=["Reversing the thermocouple wires"], choosing="The newer MAX31855 is more precise."),
        part("sensors:ttp223", "Touch button (TTP223)", "SW", "A button you touch instead of press.", "A capacitive sensor that switches its output when a finger is near the pad, even through thin plastic.",
             [("GND", "Ground."), ("IO", "Output: high while touched (by default)."), ("VCC", "Power, 2–5.5V.")], value="TTP223", pn="TTP223",
             uses=["Hidden or waterproof buttons"], mistakes=["Touching it at power-on, which calibrates it wrong"], choosing=MODULE),
        part("sensors:ky038", "Sound sensor module", "S", "Detects sound level, with a set-point output.", "A microphone and comparator on a board: the analog pin follows the sound; the digital pin switches when it's louder than the trimmer setting.",
             [("AO", "Analog sound level."), ("GND", "Ground."), ("VCC", "Power, 3.3–5V."), ("DO", "Digital: switches at the set point.")], value="KY-038",
             uses=["Clap switches", "Noise alarms"], mistakes=["Expecting to record audio from it"], choosing=MODULE),
    ],
})

# ---------------------------------------------------------------- Displays & LEDs
PACKS.append({
    "id": "displays", "name": "Displays & LEDs", "icon": "display", "version": 1,
    "summary": "Number displays, LED matrices, small screens and LED bar graphs.",
    "parts": [
        part("displays:tm1637", "4-digit display (TM1637)", "DS", "Shows four digits using two wires.", "A clock-style 4-digit display with a driver chip, so it needs just two data pins.",
             [("CLK", "Clock, to any pin."), ("DIO", "Data, to any pin."), ("VCC", "Power, 3.3–5V."), ("GND", "Ground.")], value="TM1637", pn="TM1637",
             uses=["Clocks and timers", "Counters"], mistakes=["Expecting it to be I²C; it uses its own two-wire protocol"], choosing=MODULE),
        part("displays:max7219", "8×8 LED matrix (MAX7219)", "DS", "64 LEDs you control with three wires.", "A MAX7219 driver runs an 8×8 matrix. Modules chain to make scrolling signs.",
             [("VCC", "Power, 5V."), ("GND", "Ground."), ("DIN", "Data in."), ("CS", "Chip select (load)."), ("CLK", "Clock.")], value="MAX7219", maker="Analog Devices", pn="MAX7219",
             uses=["Scrolling text", "Simple pixel games"], mistakes=["Powering many modules from a microcontroller's 5V pin"], choosing=MODULE),
        part("displays:nokia5110", "Nokia 5110 screen", "DS", "An 84×48 monochrome screen with a backlight.", "A cheap, low-power graphic screen from old phones, driven over SPI.",
             [("RST", "Reset."), ("CE", "Chip enable."), ("DC", "Data/command select."), ("DIN", "Data in."), ("CLK", "Clock."), ("VCC", "Power, 3.3V."), ("BL", "Backlight, through a resistor."), ("GND", "Ground.")],
             value="PCD8544", pn="PCD8544", uses=["Battery-powered readouts"], mistakes=["5V signals on a 3.3V screen"], choosing=MODULE),
        part("displays:lcd-i2c", "LCD I²C backpack", "U", "Runs a 16×2 LCD with just two wires.", "This small board solders to the back of a character LCD and lets a microcontroller drive it over I²C.",
             [("GND", "Ground."), ("VCC", "Power, 5V."), ("SDA", "I²C data."), ("SCL", "I²C clock.")], value="PCF8574", maker="NXP", pn="PCF8574",
             uses=["Adding a text display with few pins"], mistakes=["Contrast trimmer not adjusted, so the screen looks blank", "Wrong I²C address (0x27 or 0x3F)"], choosing=MODULE),
        part("displays:ledbar10", "10-segment LED bar graph", "DS", "Ten LEDs in a row, for level meters.", "Ten separate LEDs in one package: each has its own anode and cathode.",
             [(f"A{i}", f"Pin {i}. Anode of LED {i}, through its own resistor.") for i in range(1, 11)] + [(f"K{i}", f"Pin {21 - i}. Cathode of LED {i}.") for i in range(10, 0, -1)],
             layout="chip", value="10 LEDs", uses=["Volume and battery meters"], mistakes=["One resistor for all ten LEDs"], polarity="Anodes are usually on the side with the printed label; check yours with a battery and resistor."),
        part("displays:4digit-cc", "4-digit 7-segment (common cathode)", "DS", "Four digits you multiplex yourself.", "Segments are shared between digits: the microcontroller lights one digit at a time, fast enough that all four look on.",
             [("E", "Pin 1. Segment E."), ("D", "Pin 2. Segment D."), ("DP", "Pin 3. Decimal point."), ("C", "Pin 4. Segment C."), ("G", "Pin 5. Segment G."), ("DIG4", "Pin 6. Digit 4 common."),
              ("B", "Pin 7. Segment B."), ("DIG3", "Pin 8. Digit 3 common."), ("DIG2", "Pin 9. Digit 2 common."), ("F", "Pin 10. Segment F."), ("A", "Pin 11. Segment A."), ("DIG1", "Pin 12. Digit 1 common.")],
             layout="chip", gap=6, value="5641AS", pn="5641AS", uses=["Clocks and counters"], mistakes=["No resistor on each segment", "Driving a digit's common pin straight from a microcontroller with all segments on"],
             choosing="Pinouts vary; this is the common 5641AS. A TM1637 module is easier."),
    ],
})

# ---------------------------------------------------------------- Motors & motion
PACKS.append({
    "id": "motors", "name": "Motors & motion", "icon": "fan", "version": 1,
    "summary": "Motor driver boards, stepper drivers and relay modules for wheels, arms, pumps and fans.",
    "parts": [
        part("motors:l298n", "Motor driver board (L298N)", "U", "Drives two DC motors forward and back, up to 2A each.", "A dual H-bridge on a board with a heatsink and a 5V regulator. IN pins set direction; ENA/ENB set speed with PWM.",
             [("IN1", "Motor A direction 1."), ("IN2", "Motor A direction 2."), ("IN3", "Motor B direction 1."), ("IN4", "Motor B direction 2."), ("ENA", "Motor A speed (PWM); jumper for full speed."),
              ("ENB", "Motor B speed (PWM)."), ("+12V", "Motor power, 5–35V."), ("GND", "Ground; join to the microcontroller's."), ("+5V", "5V out (with the jumper) or in."),
              ("OUT1", "Motor A."), ("OUT2", "Motor A."), ("OUT3", "Motor B."), ("OUT4", "Motor B.")], value="L298N", maker="STMicroelectronics", pn="L298N",
             uses=["Robot cars", "Pumps that run both ways"], mistakes=["Grounds not joined", "Expecting full battery voltage at the motor (it drops about 2V)"], choosing=MODULE + " The TB6612FNG wastes much less power."),
        part("motors:tb6612", "Motor driver (TB6612FNG)", "U", "A small, efficient driver for two DC motors.", "A modern dual H-bridge: cooler and more efficient than the L298N, up to 1.2A per motor.",
             [("PWMA", "Motor A speed."), ("AIN2", "Motor A direction 2."), ("AIN1", "Motor A direction 1."), ("STBY", "Standby: high to run."), ("BIN1", "Motor B direction 1."), ("BIN2", "Motor B direction 2."),
              ("PWMB", "Motor B speed."), ("GND", "Ground."), ("VM", "Motor power, up to 13.5V."), ("VCC", "Logic power, 2.7–5.5V."), ("GND2", "Ground."), ("AO1", "Motor A."), ("AO2", "Motor A."),
              ("BO2", "Motor B."), ("BO1", "Motor B."), ("GND3", "Ground.")], layout="twoRows", gap=6, value="TB6612FNG", maker="Toshiba", pn="TB6612FNG",
             uses=["Small robots", "Battery-powered motor projects"], mistakes=["Leaving STBY low, so nothing moves"], choosing=MODULE),
        part("motors:drv8825", "Stepper driver (DRV8825)", "U", "Drives a stepper motor with up to 1/32 microstepping.", "Like the A4988 but with finer steps and higher voltage (to 45V). One pulse on STEP moves one step.",
             [("EN", "Enable, active low."), ("M0", "Microstep select 0."), ("M1", "Microstep select 1."), ("M2", "Microstep select 2."), ("RST", "Reset; join to SLP."), ("SLP", "Sleep; join to RST."),
              ("STEP", "Step pulses."), ("DIR", "Direction."), ("VMOT", "Motor power, 8.2–45V, with 100µF."), ("GND", "Motor ground."), ("B2", "Coil B."), ("B1", "Coil B."), ("A1", "Coil A."), ("A2", "Coil A."),
              ("FAULT", "Fault out; usually unused."), ("GND2", "Logic ground.")], layout="twoRows", gap=5, value="DRV8825", maker="Texas Instruments", pn="DRV8825",
             uses=["3D printers and CNC"], mistakes=["Unplugging the motor while powered", "Not setting the current limit"], choosing="It fits the same sockets as the A4988, but check which way round."),
        part("motors:uln2003-board", "Stepper board (ULN2003) for 28BYJ-48", "U", "Runs the cheap 28BYJ-48 geared stepper.", "A driver board with LEDs that show each coil. Four pins step the motor; it plugs straight into the 28BYJ-48.",
             [("IN1", "Coil 1."), ("IN2", "Coil 2."), ("IN3", "Coil 3."), ("IN4", "Coil 4."), ("+", "Motor power, 5V."), ("−", "Ground.")], value="ULN2003", pn="ULN2003",
             uses=["Slow, precise turning: blinds, clocks, turntables"], mistakes=["Expecting speed: it turns slowly"], choosing=MODULE),
        part("motors:bts7960", "High-current motor driver (BTS7960)", "U", "Drives one big DC motor, up to 40A.", "Two half-bridges for one large motor, with current sense outputs. RPWM and LPWM set speed in each direction.",
             [("RPWM", "Forward speed (PWM)."), ("LPWM", "Reverse speed (PWM)."), ("R_EN", "Forward enable: high."), ("L_EN", "Reverse enable: high."), ("R_IS", "Forward current sense."),
              ("L_IS", "Reverse current sense."), ("VCC", "Logic power, 5V."), ("GND", "Ground.")], value="BTS7960", maker="Infineon", pn="BTS7960",
             uses=["Wheelchair-sized motors, ride-on toys, winches"], mistakes=["Thin wires for the motor current"], choosing=MODULE),
        part("motors:relay-module", "Relay module (1 channel)", "K", "A relay with its driver, ready to wire to a microcontroller.", "Has the transistor and diode built in: a microcontroller pin switches the relay; the contacts switch your device.",
             [("VCC", "Power, 5V (check yours)."), ("GND", "Ground."), ("IN", "Control, from a microcontroller pin."), ("COM", "Common contact."), ("NO", "Joined to COM when on."), ("NC", "Joined to COM when off.")],
             layout="twoRows", gap=8, value="5V", uses=["Switching lamps, pumps and fans from a microcontroller"],
             mistakes=["Switching mains on a homemade board; use an enclosed, rated module and get help if unsure", "Some modules turn on when IN is low"], choosing=MODULE),
    ],
})

# ---------------------------------------------------------------- Audio
PACKS.append({
    "id": "audio", "name": "Audio", "icon": "speaker.wave.2", "version": 2,
    "summary": "Amplifiers, an MP3 player module, microphones and speakers for projects that make or hear sound.",
    "parts": [
        part("audio:dfplayer", "MP3 player (DFPlayer Mini)", "U", "Plays MP3s from a microSD card.", "A complete MP3 player: put files on a card and play them by number over serial, or with buttons. It can drive a small speaker directly.",
             [("VCC", "Power, 3.2–5V."), ("RX", "Serial in, through a 1kΩ resistor."), ("TX", "Serial out."), ("DAC_R", "Line out, right."), ("DAC_L", "Line out, left."), ("SPK1", "Speaker +."),
              ("GND", "Ground."), ("SPK2", "Speaker −."), ("IO1", "Button: previous / volume down."), ("GND2", "Ground."), ("IO2", "Button: next / volume up."), ("ADKEY1", "Resistor-ladder buttons."),
              ("ADKEY2", "Resistor-ladder buttons."), ("USB+", "USB data +."), ("USB−", "USB data −."), ("BUSY", "Low while playing.")], layout="chip", gap=7, value="DFPlayer Mini", pn="DFR0299",
             uses=["Talking toys and doorbells", "Sound effects"], mistakes=["No 1kΩ resistor on RX, causing noise", "Speaker larger than 3W"], choosing="Name files 0001.mp3, 0002.mp3… in a folder called mp3."),
        part("audio:max98357", "I²S amplifier (MAX98357A)", "U", "A 3W digital amplifier for ESP32 and Pico sound.", "Takes digital audio (I²S) straight from a microcontroller and drives a speaker, with no separate DAC.",
             [("LRC", "Word select (LRCLK)."), ("BCLK", "Bit clock."), ("DIN", "Audio data."), ("GAIN", "Gain select; leave open for 9dB."), ("SD", "Shutdown / channel select."), ("GND", "Ground."), ("VIN", "Power, 2.5–5.5V.")],
             value="MAX98357A", maker="Analog Devices", pn="MAX98357A", uses=["Internet radios and voice assistants"], mistakes=["Connecting the speaker to ground; both speaker pins are outputs"], choosing=MODULE),
        part("audio:pam8403", "Stereo amplifier (PAM8403)", "U", "A tiny 3W + 3W amplifier for two speakers.", "A class-D amplifier that runs from 5V and drives two small speakers.",
             [("L", "Left audio in."), ("G", "Audio ground."), ("R", "Right audio in."), ("+5V", "Power, 5V."), ("GND", "Power ground."), ("L+", "Left speaker +."), ("L−", "Left speaker −."), ("R−", "Right speaker −."), ("R+", "Right speaker +.")],
             value="PAM8403", pn="PAM8403", uses=["Small stereo speakers", "Adding sound to a project"], mistakes=["Joining speaker − to ground (both are driven)"], choosing=MODULE),
        part("audio:inmp441", "I²S microphone (INMP441)", "S", "A digital microphone for ESP32 projects.", "Sends clean digital audio over I²S, so there's no noisy analog wiring.",
             [("L/R", "Channel: GND for left."), ("WS", "Word select."), ("SCK", "Clock."), ("SD", "Audio data out."), ("VDD", "Power, 3.3V."), ("GND", "Ground.")], value="INMP441", pn="INMP441",
             uses=["Voice recording", "Sound-reactive lights"], mistakes=["5V power"], choosing=MODULE),
        part("audio:electret", "Electret microphone", "MK", "A tiny microphone capsule.", "Needs a resistor to power it (2.2kΩ to +) and a capacitor to pass the sound on to an amplifier.",
             [("+", "Signal and power, through 2.2kΩ to +."), ("−", "Ground (joined to the case).")], pitch=2, value="9.7mm",
             uses=["Microphone preamps"], mistakes=["No bias resistor", "Wiring it backwards"], polarity="The − pin connects to the metal case."),
        part("audio:piezo", "Piezo disc", "BZ", "A thin disc that clicks, beeps, or senses knocks.", "Bends when voltage changes, making sound; and makes voltage when tapped, so it can sense knocks.",
             [("+", "The center (white ceramic)."), ("−", "The brass edge.")], pitch=3,
             uses=["Knock sensors", "Simple tones from a microcontroller pin"], mistakes=["As a knock sensor, missing a 1MΩ resistor across it to protect the input"]),
    ],
})

# ---------------------------------------------------------------- Radio & communication
PACKS.append({
    "id": "radio", "name": "Radio & communication", "icon": "antenna.radiowaves.left.and.right", "version": 2,
    "summary": "Wireless links, RFID, and wired buses like RS-485 and CAN.",
    "parts": [
        part("radio:nrf24l01", "2.4GHz radio (nRF24L01+)", "U", "Cheap wireless links between microcontrollers.", "Sends small packets of data up to about 100 m (more with the antenna version). Talks to the microcontroller over SPI.",
             [("GND", "Pin 1. Ground."), ("CE", "Pin 3. Chip enable."), ("SCK", "Pin 5. SPI clock."), ("MISO", "Pin 7. SPI data out."), ("VCC", "Pin 2. Power, 3.3V only."), ("CSN", "Pin 4. SPI chip select."), ("MOSI", "Pin 6. SPI data in."), ("IRQ", "Pin 8. Interrupt, optional.")],
             layout="twoRows", gap=1, value="nRF24L01+", maker="Nordic", pn="NRF24L01+", uses=["Remote controls", "Wireless sensors"],
             mistakes=["5V power", "No 10µF capacitor across VCC and GND, causing dropouts"], choosing="Pin 1 (GND) has the square pad."),
        part("radio:hc12", "Long-range serial radio (HC-12)", "U", "A wireless serial cable, up to about 1 km.", "Whatever goes in one HC-12's RX comes out of the other's TX. No library needed.",
             [("VCC", "Power, 3.2–5.5V."), ("GND", "Ground."), ("RXD", "Serial in."), ("TXD", "Serial out."), ("SET", "Low to change settings.")], value="HC-12",
             uses=["Long-range sensors", "Remote switches"], mistakes=["TX to TX: they cross over"], choosing=MODULE),
        part("radio:rc522", "RFID reader (RC522)", "U", "Reads RFID cards and key fobs.", "Reads 13.56MHz cards and tags over SPI, up to about 2 in away.",
             [("SDA", "SPI chip select."), ("SCK", "SPI clock."), ("MOSI", "SPI data in."), ("MISO", "SPI data out."), ("IRQ", "Interrupt, unused."), ("GND", "Ground."), ("RST", "Reset."), ("3.3V", "Power, 3.3V only.")],
             value="RC522", maker="NXP", pn="MFRC522", uses=["Door locks and attendance", "Toys that react to cards"], mistakes=["5V power"], choosing=MODULE),
        part("radio:max485", "RS-485 module (MAX485)", "U", "Long wired serial links, up to 1200 m.", "Turns a microcontroller's serial into RS-485, which works over long twisted-pair cable and lets many devices share it.",
             [("RO", "Receive out, to RX."), ("RE", "Receive enable, active low."), ("DE", "Transmit enable."), ("DI", "Transmit in, from TX."), ("VCC", "Power, 5V."), ("B", "Line B."), ("A", "Line A."), ("GND", "Ground.")],
             layout="twoRows", gap=6, value="MAX485", maker="Analog Devices", pn="MAX485", uses=["Sensors far from the controller", "Modbus devices"],
             mistakes=["Forgetting to switch DE and RE when sending"], choosing=MODULE),
        part("radio:mcp2515", "CAN bus module (MCP2515)", "U", "Connects to car and machine CAN networks.", "A CAN controller and transceiver: lets a microcontroller read or send on a CAN bus, like a car's.",
             [("INT", "Interrupt out."), ("SCK", "SPI clock."), ("SI", "SPI data in."), ("SO", "SPI data out."), ("CS", "SPI chip select."), ("GND", "Ground."), ("VCC", "Power, 5V.")],
             value="MCP2515", maker="Microchip", pn="MCP2515", uses=["Reading car data", "Robot networks"], mistakes=["Sending on a car's bus without knowing what it does"], choosing=MODULE),
        part("radio:rf433-tx", "433MHz transmitter", "U", "A very simple one-way radio transmitter.", "Sends on/off pulses at 433MHz. Pairs with the 433MHz receiver for simple remotes.",
             [("DATA", "Data in."), ("VCC", "Power, 3–12V (more volts, more range)."), ("GND", "Ground.")], value="FS1000A",
             uses=["Simple remotes", "Controlling plug-in remote sockets"], mistakes=["No antenna: a 17 cm wire helps a lot"], choosing=MODULE),
        part("radio:rf433-rx", "433MHz receiver", "U", "Receives pulses from a 433MHz transmitter or remote.", "Outputs the pulses it hears. Libraries like RCSwitch decode them.",
             [("VCC", "Power, 5V."), ("DATA", "Data out."), ("DATA2", "Data out (joined to DATA)."), ("GND", "Ground.")], value="XY-MK-5V",
             uses=["Receiving remote buttons"], mistakes=["No antenna"], choosing=MODULE),
    ],
})

# ---------------------------------------------------------------- Connectors
PACKS.append({
    "id": "connectors", "name": "Connectors", "icon": "cable.connector", "version": 2,
    "summary": "Programming headers, plug-in connectors and terminal blocks for wiring boards together.",
    "parts": [
        part("connectors:isp6", "ISP programming header (2×3)", "J", "For loading code onto bare AVR chips.", "The standard 6-pin header used to program ATmega and ATtiny chips with a programmer.",
             [("MISO", "Pin 1. To the chip's MISO."), ("SCK", "Pin 3. To SCK."), ("RST", "Pin 5. To RESET."), ("VCC", "Pin 2. Power."), ("MOSI", "Pin 4. To MOSI."), ("GND", "Pin 6. Ground.")],
             layout="twoRows", gap=1, pitch=1, uses=["Programming a bare ATmega328P or ATtiny"], mistakes=["Cable plugged in the wrong way round"], polarity="Pin 1 (MISO) is marked by a triangle or square pad."),
        part("connectors:ftdi6", "FTDI serial header (1×6)", "J", "For a USB-serial adapter.", "The common 6-pin header for USB-serial adapters, used to program boards like the Pro Mini.",
             [("GND", "Ground."), ("CTS", "Clear to send; usually unused."), ("VCC", "Power from the adapter."), ("TX", "Adapter's TX, to the board's RX."), ("RX", "Adapter's RX, from the board's TX."), ("DTR", "Resets the board for uploading (via 100nF).")],
             uses=["Programming and debugging"], mistakes=["Mixing 3.3V and 5V adapters"]),
        part("connectors:idc10", "Ribbon cable header (2×5)", "J", "A 10-pin box header for ribbon cables.", "Connects a 10-wire flat cable to the board. The box has a slot so the cable only fits one way.",
             [(str(i), f"Pin {i}.") for i in [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]], layout="twoRows", gap=1, uses=["Joining two boards", "Panel connections"], mistakes=["Pin numbering: odd pins on one row, even on the other"],
             polarity="The slot in the box sets the way round; pin 1 has a triangle."),
        part("connectors:jst-xh2", "JST-XH 2-pin", "J", "A small polarized connector, common on battery packs.", "Plugs in only one way, so + and − can't be swapped.",
             [("1", "Pin 1."), ("2", "Pin 2.")], pitch=1, uses=["Battery packs", "Sensors and fans"], mistakes=["Assuming pin 1 is + on every pack"], choosing="XH spacing is 2.5 mm, very close to 0.1 in."),
        part("connectors:jst-xh4", "JST-XH 4-pin", "J", "A 4-pin polarized connector.", "Plugs in only one way.", [("1", "Pin 1."), ("2", "Pin 2."), ("3", "Pin 3."), ("4", "Pin 4.")],
             uses=["I²C sensors", "Balance leads"], mistakes=["Crimping wires in a different order on each end"]),
        part("connectors:terminal4", "Screw terminal (4)", "J", "Clamps four wires with screws.", "Four screw terminals at 5.08 mm spacing.", [("1", "Wire 1."), ("2", "Wire 2."), ("3", "Wire 3."), ("4", "Wire 4.")],
             pitch=2, uses=["Motor and power wiring", "Sensors on long wires"], mistakes=["Clamping on the insulation"]),
        part("connectors:usb-a", "USB-A socket", "J", "A full-size USB socket, to power USB gadgets.", "Gives 5V to whatever is plugged in, like a phone cable or a USB light.",
             [("VBUS", "5V out."), ("D−", "Data −; unused for power only."), ("D+", "Data +; unused for power only."), ("GND", "Ground.")], uses=["Charging ports"], mistakes=["Supplying more current than your power source allows"]),
    ],
})

# ---------------------------------------------------------------- Timing & protection
PACKS.append({
    "id": "timing", "name": "Timing & protection", "icon": "clock", "version": 2,
    "summary": "Clock oscillators, crystals, protection diodes and noise filters.",
    "parts": [
        part("timing:osc14", "Crystal oscillator (full can)", "Y", "A complete clock source: power in, square wave out.", "Unlike a bare crystal, it needs no capacitors: give it power and it outputs a clock signal.",
             [("NC", "Pin 1. Not connected (or enable on some)."), ("GND", "Pin 7. Ground."), ("OUT", "Pin 8. Clock out."), ("VCC", "Pin 14. Power, usually 5V.")], layout="chip", pitch=6, value="16MHz",
             uses=["Clocks for logic and microcontrollers"], mistakes=["Misreading the pin positions: they're the four corners of a 14-pin chip"], polarity="The sharp corner (with a dot) is pin 1."),
        part("timing:crystal32k", "Watch crystal (32.768kHz)", "Y", "The crystal in every watch.", "32,768 halves 15 times to exactly one second, so it's perfect for clocks.",
             [("1", "One side."), ("2", "Other side.")], value="32.768kHz", uses=["Real-time clocks"], mistakes=["Long traces or heat damage when soldering"]),
        part("timing:tvs", "TVS diode", "D", "Absorbs voltage spikes to protect a circuit.", "Does nothing in normal use, then clamps sudden spikes (from static, motors or long wires) before they reach your parts.",
             [("A", "Anode, to ground."), ("K", "Cathode, the stripe, to the line being protected.")], pitch=4, value="P6KE6.8A", pn="P6KE6.8A",
             uses=["Protecting inputs on long wires", "Car power"], mistakes=["Choosing one that clamps below your normal voltage"], polarity="The stripe marks the cathode on one-way TVS diodes."),
        part("timing:ferrite", "Ferrite bead", "FB", "Blocks high-frequency noise on a wire.", "Lets DC and low frequencies through but soaks up fast noise.", [("1", "One end."), ("2", "Other end.")], pitch=3,
             uses=["Keeping motor or Wi-Fi noise off a sensor's power"], mistakes=["Expecting it to filter low-frequency hum"]),
        part("timing:mov", "Varistor", "RV", "Clamps large voltage surges.", "A part that conducts only above its rated voltage, absorbing surges.", [("1", "One side."), ("2", "Other side.")], pitch=3, value="14V",
             uses=["Surge protection on low-voltage DC inputs"], mistakes=["Using it on mains without a fuse and proper enclosure"]),
    ],
})
