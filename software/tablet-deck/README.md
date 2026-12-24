# Tablet Deck

Big buttons on an old tablet that run a fixed list of actions on this PC over home Wi-Fi.

## Run
1. Double-click `Start-Tablet-Deck.bat`.
2. On the tablet (same Wi-Fi), type the address the window shows, then the PIN.
3. Close with the Stop button, Ctrl+C, or close the window. It also quits after 2 hours with no taps.

Buttons: media keys, volume, open WKP Reports, WWD folder, YouTube Studio, StreamYard.
Folders and pages open on the PC screen. Change buttons in `ACTIONS` in `deck.py`.

## Safety and limits
- Binds to the home network address only, answers only that subnet, needs a new PIN each start, locks after 5 wrong PINs.
- Plain HTTP: someone already on your Wi-Fi and listening could read the PIN. Do not run it on public or guest Wi-Fi.
- No port forwarding on the router, ever.
- Windows already has an allow rule for python.exe (Private and Public), so no firewall change was needed or made. The rule is broad; this was read, not tested from a second device.
- Cost: $0, Python standard library only.

## Tests
`python test_deck.py` (7 tests, loopback, no real key presses).
Not tested: the tablet itself, an Android 4.x browser, the real key presses.
