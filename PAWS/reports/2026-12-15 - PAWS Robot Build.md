# PAWS Robot Build: shopping list and learning path

Date: 2026-12-15. Type: SOURCING. Research only. Nothing bought, nothing contacted, no account made.
Prices are from the live product pages read on 2026-12-15 and sit in `hardware\PAWS-BOM.xlsx` (rows 32 to 66, status RESEARCH - NOT ORDERED). The BOM is the source. The tables below copy its numbers because Zac asked for the list in one place. Tax and shipping were not retrieved and are not in any total. Lead times were not retrieved for any part, only stock status.

## Bottom line

- Cheapest start: 42.29 dollars. A camera board that looks at you, a pan and tilt neck with two servos, power, and the capacitors. No screen yet.
- With the Scout face screen: 64.28 dollars. If Zac already owns the Waveshare screen it stays at 42.29 dollars.
- Recommended first robot, with distance sensing: 79.23 dollars (64.28 plus the 14.95 dollar sensor, from the screen-bought case).
- Top pick for the eyes: Freenove ESP32-S3 WROOM CAM, 19.99 dollars. It is the only camera board found whose product page never mentions a microphone. That is not yet proof of none. See the gate below.
- Zac owns no Waveshare screens, so the screen is in every total. Fewest orders: two (Freenove plus Adafruit), 90.13 dollars before Adafruit shipping. Full links and plans are in the buying section.
- Zac must decide four things, listed at the end. Nothing is ordered.

## How this reuses the plan

The old MAC spec (Build 2) is a camera-tracking robot with a browser face and two servos. This build keeps that. The one change is that the face moves from a browser to the locked Waveshare ESP32-S3-Touch-LCD-1.69, because Zac wants a screen on the robot.

The Waveshare board is its own ESP32-S3. It has no camera port and only four free pins on its header (PARTS-RESEARCH.md). So this is a two-board robot:

1. Eyes and neck board: a camera ESP32-S3 that finds your face and drives two servos.
2. Face board: the Waveshare screen draws Scout. The two boards talk over the header UART pair, two wires, or ESP-NOW wireless. Either way no pins are fought over, which also sidesteps the PAWS-007 SD against audio problem.

The Waveshare board already carries touch, an IMU and a battery connector (PARTS-RESEARCH.md), so the list has no separate touch sensor or IMU in the core build.

The 2026-10-07 Raspberry Pi 5 idea (PAWS-008) is not used here. A robot head at this size does not need it.

## Child-safety gate, read this first

- Every camera board retrieved except the Freenove carries a microphone on the board: Waveshare (dual mic array), DFRobot (mic and speaker), Adafruit MEMENTO (analog mic), Seeed XIAO Sense (digital mic). The Freenove page does not list one. The schematic was not read.
- The gate says no microphone on a device a person under 18 could touch, and no data collection. A camera is data capture.
- So this robot is treated as an adult-only bench prototype on Zac's desk, on the home lab network only. Face tracking runs on the board. No recording, no streaming off the board, no cloud, no LLM. The mic, if one is fitted, is never started in firmware.
- Nothing from this build touches the Columbia County network, ever. A VPN that lets it travel would be a home-lab VPN only, never a county link.
- Whether a prototype like this satisfies the gate is Zac's call, queued as PAWS-010. Any version meant for anyone under 18 needs a board with no mic and a camera decision. That is not designed here.
- Credentials never go in firmware: NVS plus the captive portal.

## Shopping list: one robot

Three or more suppliers are shown wherever they were retrieved. Parts marked "fewer than three" are commodity parts where only one source was read this pass. Fix that before any order.

### 1. Camera board (the eyes)

| Option | Price in US dollars | Stock at check | Mic on board | Why |
|---|---|---|---|---|
| Freenove ESP32-S3 WROOM CAM FNK0085, 8 MB (TOP PICK) | 19.99 (16 MB version 21.99) | available | none listed, not confirmed | Camera, microSD and USB-OTG, cheap, only one with no mic listed. Sold by Freenove, store.freenove.com |
| DFRobot ESP32-S3 AI Camera DFR1154 | 18.90 | in stock | yes, plus speaker | Cheapest, but built for voice chat. Wrong fit for the gate |
| Waveshare ESP32-S3-CAM (OV5640 page) | 16.99 to 21.99 depending on camera variant | not retrieved | yes, dual | Four camera variants, which costs what was not retrieved |
| Adafruit MEMENTO | 34.95 | in stock | yes, analog | Camera plus 1.54 inch screen plus accelerometer on one board |
| Seeed XIAO ESP32S3 Sense (old MAC spec) | NOT AVAILABLE in US dollars | out of stock at The Pi Hut | yes, digital | Seeed and DigiKey blocked reading. Left out of every total |

Open risk on the top pick: that it has enough free pins for two servo signals, two I2C wires and two UART wires after the camera and SD slot take theirs. Not verified. Check the pin map before ordering.

### 2. Face screen

| Option | Price in US dollars | Stock | Fit |
|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-1.69 (locked) | 21.99 | in stock | Fits as the face. 240 by 280, touch, IMU, battery connector. No camera port, so it cannot be the eyes |
| Waveshare ESP32-S3-Touch-LCD-1.28, round | 21.99 | in stock | Round alternate, specs not read |
| Adafruit ESP32-S3 Reverse TFT Feather | 24.95 | out of stock | Alternate |

Ownership conflict: CLAUDE.md says two units are ordered, projects.md says zero parts ordered, and the 10-15 log says the purchase was paused. Not verified either way. Totals below show both cases.

### 3. Move it: two servos and a bracket (cheapest motion)

| Part | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Servo, 2 needed | Adafruit SG92R 5.95 each, in stock | Pololu FS90 8.40 each, in stock | SparkFun ROB-09065 12.95 each, stock not retrieved |
| Pan-tilt bracket | Adafruit unassembled kit 4.95, in stock | SparkFun multi attachment 6.75 | SparkFun single attachment 11.50 |

Adafruit also lists an assembled kit with servos at 18.95 dollars. It was out of stock. A printed bracket is possible, cost NOT AVAILABLE. Camera board weight against micro servo torque is not verified. Weigh the finished head before the first move.

Later, to make it roll instead of turn: Adafruit 2WD round chassis with motors 24.95 (in stock), Pololu Romi 39.95 (in stock, motors included), SparkFun Shadow 14.95 (no motors in its parts list, not like for like). Add a DRV8833 motor driver, Adafruit 5.95 or Pololu 10.95. A battery pack for the motors was not priced.

### 4. Sensors

| Sensor | Option 1 | Option 2 | Option 3 | Option 4 |
|---|---|---|---|---|
| Distance (time of flight) | Adafruit VL53L1X 14.95, to 4 meters, in stock (PICK) | Adafruit VL53L0X 14.95, to 1 meter | Pololu VL53L1X 22.95 | SparkFun VL53L1X 29.95 |
| Touch | The Waveshare screen is already touch | A bare copper pad on a free pin, 0 | Adafruit AT42QT1010 pad 5.95 (optional) | |
| Motion | Waveshare onboard IMU, 0 | MEMENTO onboard accelerometer, 0 | | |
| Microphone | none specced | | | |

The distance sensor talks over I2C at address 0x29. Whether that collides with anything on the Waveshare bus is not verified. Check on the bench.

### 5. Power

- The two servos run on a 5 volt supply, not a small lithium cell. A 3.7 volt 500 milliamp-hour cell (Adafruit 7.95, in stock) will brown out under two servos. Use it only for the screen board if wanted.
- Cheapest: a USB wall charger or power bank Zac owns, plus an Adafruit USB-C socket breakout, 3.50, in stock, to tap 5 volts. Whether Zac owns a suitable charger is not verified.
- Capacitors, Adafruit pack of ten 100 microfarad 16 volt, 1.95. One across each servo. This is a build rule, not optional.
- Software angle limits on both servos before the first move.

### Totals (US dollars, no tax, no shipping, no jumper wires or breadboard, not priced)

| Build | Contents | Total |
|---|---|---|
| Cheapest start | Freenove camera 19.99, pan-tilt kit 4.95, two SG92R 11.90, capacitors 1.95, USB-C breakout 3.50 | 42.29 |
| Cheapest start plus a spare camera board (scaffold rule: two boards is a project) | add 19.99 | 62.28 |
| Start plus face screen, screen not owned | add 21.99 | 64.28 |
| Start plus face screen, screen owned | add 0 | 42.29 |
| Recommended first robot, screen not owned | add distance sensor 14.95 | 79.23 |
| Recommended first robot, screen owned | | 57.24 |
| Later, mobile version | recommended first robot plus 2WD chassis 24.95 plus motor driver 5.95, battery pack not priced | 110.13 |
| Optional on top | head-pat pad 5.95, 500 milliamp-hour cell 7.95 | 13.90 |

## Where to buy the whole robot

Zac owns no Waveshare screens, so the screen is in every total. Prices were read from the store pages on 2026-12-15. Shipping cost needs a cart and a ZIP at Adafruit and Waveshare, and no cart was opened, so shipping there is NOT AVAILABLE. Lead times are NOT AVAILABLE for every store, only the shipping times each store publishes.

### Every part, link, store, price

| Part | Store | Price in US dollars | Link |
|---|---|---|---|
| Camera board, Freenove ESP32-S3 WROOM CAM, 8 MB | Freenove | 19.99 | https://store.freenove.com/products/fnk0085 |
| Face screen, Waveshare ESP32-S3-Touch-LCD-1.69 | Waveshare | 21.99 | https://www.waveshare.com/esp32-s3-touch-lcd-1.69.htm |
| Pan-tilt kit, unassembled | Adafruit | 4.95 | https://www.adafruit.com/product/1968 |
| Servo SG92R, 2 needed at 5.95 | Adafruit | 11.90 | https://www.adafruit.com/product/169 |
| Capacitors, 100 microfarad, pack of 10 | Adafruit | 1.95 | https://www.adafruit.com/product/2193 |
| USB-C socket breakout | Adafruit | 3.50 | https://www.adafruit.com/product/4396 |
| Distance sensor VL53L1X | Adafruit | 14.95 | https://www.adafruit.com/product/3967 |
| Jumper wires, male to male, 20 pack | Adafruit | 1.95 | https://www.adafruit.com/product/1957 |
| Jumper wires, female to male, 20 pack | Adafruit | 1.95 | https://www.adafruit.com/product/1953 |
| Half-size breadboard | Adafruit | 5.00 | https://www.adafruit.com/product/4539 |
| USB-C data cable, A to C, 1 meter | Waveshare | 1.19 | https://www.waveshare.com/usb-a-to-usb-c-cable-1m.htm |

All eleven showed in stock when read. The cable is only needed if Zac has no data-capable USB-C cable. Adafruit sells the same kind at 4.95 (product 4474). Ownership of jumpers, breadboard and cable is not known, so they are listed as extras.

Core robot 79.23 plus extras (wires 3.90, breadboard 5.00, cable 1.19) is 89.32 dollars before shipping and tax.

### The orders

Plan A, three orders, matches the locked Waveshare screen:
1. Freenove, 19.99. Free standard shipping per their policy. They ship within 2 working days, delivery time shown only at checkout, NOT AVAILABLE.
2. Waveshare, screen plus cable, 23.18. Ships from China. Waveshare says orders go out within 3 business days, DHL about 3 to 8 working days, e-packet 7 to 15 working days. Shipping cost is worked out at checkout, NOT AVAILABLE.
3. Adafruit, 46.15. USPS Ground Advantage 2 to 5 business days after it ships, Priority 3 to 5 days, orders usually ship in 1 to 2 business days, and Adafruit warns of USPS delays this holiday season. Shipping cost NOT AVAILABLE.
All-in: 89.32 plus Adafruit and Waveshare shipping, NOT AVAILABLE.

Plan B, two orders, best fewest-orders pick if Zac accepts a different screen for the prototype:
1. Freenove, camera board 19.99 plus Freenove ESP32 Touch Display CYD, 2.8 inch touch, 23.99 (https://store.freenove.com/products/fnk0104), 43.98, free shipping. The CYD is its own ESP32-S3 screen board and ships with a speaker and a USB A to C cable, so the cable is covered. It is bigger than the locked 240 by 280 Scout screen, so Scout art would be redrawn. That swap is Zac's call.
2. Adafruit, 46.15.
All-in: 90.13 plus Adafruit shipping, NOT AVAILABLE. Freenove adds nothing.

Plan C, one order, Adafruit only: swap the camera board and screen for the Adafruit MEMENTO (https://www.adafruit.com/product/5420, 34.95, camera plus 1.54 inch screen plus accelerometer on one board), add the cable at 4.95. Total 86.05 plus shipping NOT AVAILABLE. Caveats: analog microphone on the board, servo pins on its two ports NOT VERIFIED, not the locked screen.

Plan D, one board with camera and screen, simplest wiring: Freenove Development Kit FNK0086 (https://store.freenove.com/products/fnk0086), 59.99, 2.8 inch touch screen, camera and stereo speakers on one ESP32-S3 board. Free shipping. Plus Adafruit 46.15 gives 106.14. Simpler, not cheaper. Microphone not listed on the page and not confirmed.

Is there a ready-made version? No ESP32-S3 camera pan-tilt robot was found at Adafruit, Freenove or Waveshare. Adafruit sells an assembled pan-tilt kit with servos at 18.95 (product 1967), out of stock. Freenove sells a 4WD car kit with an ESP32 camera at 63.99 (https://store.freenove.com/products/fnk0053), which rolls but does not turn a head, needs two 18650 cells and a charger that are not included, and uses the older ESP32, not the S3. Amazon, DigiKey and Mouser could not be read by machine (Amazon blocks price reads, DigiKey and Mouser blocked), so neither a one-cart check there nor a price from them is available. The Freenove starter kits (FNK0082 to FNK0084, 31.99 to 59.99) include the same camera board, but their parts lists are in pictures and were not read.

Best plan: Plan B, two orders, 90.13 dollars plus Adafruit shipping. If Zac wants the locked Waveshare screen, Plan A, three orders, 89.32 plus shipping on two of them.

## How the 3D holographic desk assistants are built

Prices for fans and pyramids were not retrieved. NOT AVAILABLE.

| Method | How it works | Real cost |
|---|---|---|
| Pepper's ghost pyramid | A phone or screen lies flat under a four-sided clear plastic pyramid. Each side reflects one view, so a dark-background animation floats in the middle. It is a reflection, not a true hologram | Clear plastic sheet plus a phone or screen already owned. Sheet price NOT AVAILABLE. Start with a cut-up clear CD case |
| Spinning LED fan | A strip of LEDs on a fast spinning arm draws an image in the air through persistence of vision. Needs custom video and the blades are exposed and fast. Keep out of reach of children and pets | Retail fan price NOT AVAILABLE. Not recommended for a first build |
| Screen illusion | A normal screen plus a camera tracks your head and redraws the scene from your angle, so the display seems to have depth. No special glass. This pairs with the camera in the robot | 0 on a screen you own |
| Transparent display | A see-through OLED shows lit pixels floating in glass. Waveshare 1.51 inch, 128 by 64, light blue only | 19.99 dollars, out of stock at check. The October report showed 28.56 to 39.14 dollars at resellers |

How they travel: Bluetooth Low Energy pairs the device with a phone, USB serial links it to a PC, and a home VPN lets it reach home from outside. The ESP32-S3 has Bluetooth Low Energy and Wi-Fi on the chip. Under the PAWS gates the VPN is home lab only, never the county network, never a device a minor uses.

Zac is not behind. The hologram builds he saw are a screen and a reflector. The part he needs first is what a robot needs anyway: a board that draws on a screen, reads a camera and moves a servo.

## Learning path, tiny steps, free

Do them in order. Steps 1 to 4 need no hardware. Resource names are given from general knowledge. The links were not opened this pass.

1. Run what already exists. Double click `PAWS\sim\Run Scout.bat`. This is the Scout state machine on the PC. It proves the logic before any board arrives.
2. Learn the one idea behind everything: a loop that reads inputs, decides, then drives outputs. Read the first page of `PAWS\sim\README.md`.
3. Try a web simulator that runs ESP32 code with servos and a screen for free (Wokwi). Move one virtual servo. Success is a servo arm sweeping 0 to 90.
4. Read the pin map of the Freenove board and the Waveshare 1.69 wiki. Fill one row per wire: what, which pin. This also answers the open pin risk above.
5. After approved parts arrive: install the Arduino IDE and the ESP32 board package. Upload Blink. Success is a light flashing.
6. Run the CameraWebServer example that ships with the ESP32 Arduino package. Success is your own face in a browser tab on the home network.
7. Move one servo with a sweep sketch, capacitor across it, angle limits first. Then the second servo.
8. Turn the web camera view into a face position (left, right, up, down numbers) using the face detection that ships with the example.
9. Make the servos turn toward that position. Slow it down so it eases, never snaps.
10. Add the Waveshare screen. Send it one word over the UART wires (happy, curious, asleep) and have it show a Scout mood from the PC sim sprites.
11. Add the distance sensor so Scout reacts to something close.

Free places to learn: the Arduino and Espressif ESP32 documentation, the Waveshare wiki for the 1.69 board, Adafruit Learn guides for servos and time of flight sensors, Random Nerd Tutorials for ESP32 camera and servo projects, and Wokwi for the no-hardware practice.

## Decisions queued

- PAWS-2026-12-15-01 (PAWS-009): spend approval, exact items and total.
- PAWS-2026-12-15-02 (PAWS-010): camera and microphone gate for this robot.
- PAWS-2026-12-15-04 (PAWS-012): which buy plan, and whether a 2.8 inch Freenove screen may stand in for the locked Waveshare screen on the prototype.
- PAWS-2026-12-15-03 (PAWS-011): confirm PAWS moves out of ACTIVE-UNSCHEDULED. PAWS stays paused in CLAUDE.md until Zac says so himself. This research ran as read only.

## Not verified

- Free pin count on the Freenove board for this wiring.
- Whether Zac holds the Waveshare screens.
- Whether the Freenove board carries a microphone.
- Servo torque against head weight.
- Lead times, shipping and tax on every row.
- Seeed XIAO Sense price in US dollars.
- Learning resource links.
- No devils-advocate or qa-director pass yet.
