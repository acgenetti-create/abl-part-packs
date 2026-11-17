# A Better Life — part packs

Extra electronic parts for the circuit board designer in the A Better Life app. Each pack is a set of parts with
real pin layouts, part numbers and a short lesson (how it works, what each pin does, uses, choosing one, common mistakes).

In the app: **Projects → Electrical → Parts guide → Get more part packs**, or **Add a part → Get more part packs** in the designer.

## Packs

| Pack | What's in it |
| --- | --- |
| Microcontrollers | Raspberry Pi Pico, ESP32 DevKit, ESP-01, ATmega328P, ATtiny84 |
| Logic chips | 74HC gates, decoder, multiplexer, shift register, flip-flops, counter |
| Power | Lithium charger, battery holders, regulators, buck and boost modules |
| Sensors | Weather, light, distance, weight, current, thermocouple, touch, sound |
| Displays & LEDs | 4-digit displays, LED matrix, Nokia 5110, LCD backpack, bar graph |
| Motors & motion | L298N, TB6612FNG, DRV8825, ULN2003 board, BTS7960, relay module |
| Audio | DFPlayer Mini, I²S amp and mic, PAM8403, electret mic, piezo |
| Radio & communication | nRF24L01+, HC-12, RC522 RFID, RS-485, CAN, 433MHz |
| Connectors | ISP and FTDI headers, ribbon header, JST-XH, screw terminals, USB-A |
| Timing & protection | Oscillators, watch crystal, TVS diode, ferrite bead, varistor |

## How it's checked

- `index.json` lists every pack with its SHA-256 and is signed (`index.json.sig`, Ed25519 / Curve25519).
  The app has the public key built in and refuses an index that doesn't verify, or a pack whose checksum doesn't match.
- Packs are plain data. The app checks every field against strict limits, and only accepts https links.
- Downloading sends nothing about the person using the app.

## Publishing

1. Edit `source/packs.py` (bump a pack's `version` when it changes).
2. `python3 tools/build.py` — writes `packs/*.json` and `index.json`, and checks pin names and ids.
3. `swift tools/sign.swift` — signs `index.json` with the private key kept outside this repository.
4. Commit and push.

Pin layouts follow the parts' datasheets, but modules from different makers vary. Always check against the part you have
before ordering a board.
