# Old Galaxy Tab 2

## Send me this first
The model number. On the tablet: Settings, About device, Model number. It starts with GT-P.

## Try the button page before you wipe anything
It runs in the tablet's own web browser, so no flashing is needed to use it.

1. On the PC, open the folder D:\WKP\software\tablet-deck.
2. Double-click Start-Tablet-Deck.bat. A black window shows an address and a PIN.
3. Connect the tablet to your home Wi-Fi. Not the guest network.
4. On the tablet, open the browser and type the address exactly, starting with http://
5. Type the PIN and tap Enter PIN.
6. Tap a button. Folders and web pages open on the PC screen.
7. When done, tap Stop the deck.

If Windows asks to allow Python, stop and tell me before you click anything.

## Flashing, draft
Do not start until I have your model number. Flashing erases everything, and a wrong file can brick the tablet.

| Your model | What the sources show |
|---|---|
| GT-P3110, P3113, P5110, P5113 (Wi-Fi) | LineageOS 13.0 (Android 6). No longer maintained, and the LineageOS site has no ready-made download. TWRP recovery file is still posted. |
| GT-P3100, P5100 (cellular) | TWRP lists them. The LineageOS page does not cover them. |

For the Wi-Fi models, the LineageOS page goes like this:

1. Start the stock tablet once and check that everything works. Remove your Google account from it.
2. Copy off anything you want to keep.
3. Download mode: tablet off, hold Volume Up and Power.
4. From the PC, put TWRP on the tablet with the samloader-rs tool.
5. Go straight into recovery: tablet off, hold Volume Down and Power. If you let it start normally first, the old recovery comes back.
6. In TWRP, wipe, then load the new system. Format Data erases all files.

The open item is step 6: a system file to load. I will check for one once I know your model.

## Sources, read 2026-12-23
- https://wiki.lineageos.org/devices/espressowifi/install/variant1/
- https://dl.twrp.me/espressowifi/
- https://twrp.me/Devices/Samsung/
