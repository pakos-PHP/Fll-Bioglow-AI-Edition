# Orange sensor — Word Blocks design

Open https://canvas.legoeducation.com and select Word Blocks. Connect the Color Sensor and Single Motor.

```text
WHEN PROGRAM STARTS
  Set single motor speed to 50%
  Set stopping behavior to HOLD (if available)
  Stop single motor
  FOREVER
    IF color sensor detects ORANGE
      Start single motor clockwise
    ELSE
      Stop single motor
```

Use a continuous rotation block, not a timed or degree-limited rotation. Change 50% to adjust speed. If the editor offers color-change events with both orange and not-orange conditions, use two event scripts (start on orange, stop on leaving orange) instead of continuously issuing motor commands.

This is a reconstruction guide, not an importable Canvas project. Check actual block labels and whether HOLD is available in your editor. If there is no HOLD option, use the available stop block; active position holding is not guaranteed in that case.
