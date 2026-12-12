# FLL Future Edition — v1

Python editor: https://beta.python.legoeducation.com/
Word Blocks editor: https://canvas.legoeducation.com/

Use LEGO Education Computer Science & AI wireless hardware, not SPIKE Prime or Pybricks. Replace every YOUR_SERIAL with the matching connection-card serial, and change the card color constant if necessary. The two Python programs are separate projects.

Controller: left lever up/down = proportional forward/reverse, right lever up/down = proportional left/right steering. Straight maximum 100%; when steering, both wheel speeds are capped at 40%. Neutral holds the wheel positions. Both lever signs are configurable. Orange motor: continuous clockwise rotation at adjustable SPEED while orange is detected; hold when orange disappears.

No explicit sleep, timed movement, or delay is programmed. The loops read cached sensor values and only send commands when the requested output changes. Bluetooth, firmware, browser runtime and motor acceleration still introduce latency. Stop/hold is attempted on normal exit or a detected sensor disconnect while the motor remains connected; a lost motor connection cannot receive a stop command. Test hardware and direction with the wheels raised. The block files are written assembly guides, not native importable projects; exact block capabilities are not verified.

API references:
- https://github.com/LEGO/LEGOEducation/blob/main/controller.md
- https://github.com/LEGO/LEGOEducation/blob/main/colorsensor.md
- https://github.com/LEGO/LEGOEducation/blob/main/function_description.md
- https://github.com/LEGO/LEGOEducation/blob/main/constants.md
