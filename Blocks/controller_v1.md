# Controller — Word Blocks design

Open https://canvas.legoeducation.com and create a Word Blocks project. Connect the Controller and Double Motor using their connection cards.

The following is a block reconstruction guide, not an importable Canvas project. Block availability and names depend on the current Canvas release.

## Desired block logic

```text
WHEN PROGRAM STARTS
  Set movement stopping behavior to HOLD (if available)
  FOREVER
    Set F to left lever percentage
    Set T to right lever percentage
    IF absolute F <= 3: set F to 0
    IF absolute T <= 3: set T to 0
    IF T = 0
      IF F = 0: stop movement
      ELSE: start tank movement with left F, right F
    ELSE
      Set L to (F - T) * 0.4
      Set R to (F + T) * 0.4
      Set scale to 40 / max(40, absolute L, absolute R)
      Start tank movement with left L * scale, right R * scale
```

Use continuous movement blocks rather than movement for seconds or degrees. No timed wait blocks.

If your Canvas only offers discrete lever events, use separate forward/backward/left/right events and a neutral stop event, with straight speed 100 and turning speed 40. This is a fixed-speed fallback, not proportional mixed steering. If the editor does not expose hold or independent wheel speed/arithmetic inputs, the exact Python behavior cannot be reproduced with those blocks. Verify the available blocks in the live editor.

Check that pushing either lever up produces positive input. If not, reverse the relevant sign. Test with wheels raised first.
