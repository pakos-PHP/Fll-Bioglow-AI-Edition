import legoeducation as le

# Enter the color and four-digit serial from each connection card.
DRIVE_CARD = (le.LEGO_COLOR_AZURE, "YOUR_SERIAL")
CONTROLLER_CARD = (le.LEGO_COLOR_AZURE, "YOUR_SERIAL")
DRIVE_MAX = 100
TURN_MAX = 40
DEADZONE = 3
LEFT_SIGN = 1
RIGHT_SIGN = 1

drive = le.DoubleMotor()
controller = le.Controller()

def lever(value):
    return 0 if abs(value) <= DEADZONE else max(-100, min(100, value))

try:
    drive.connect(card_color=DRIVE_CARD[0], card_serial=DRIVE_CARD[1])
    if not drive.connected:
        raise RuntimeError("Double Motor not connected")
    drive.movement_set_end_state(le.MOTOR_END_STATE_HOLD)
    drive.movement_stop()
    controller.connect(card_color=CONTROLLER_CARD[0], card_serial=CONTROLLER_CARD[1])
    if not controller.connected:
        raise RuntimeError("Controller not connected")
    last = (0, 0)
    while drive.connected and controller.connected:
        forward = LEFT_SIGN * lever(controller.sensor.leftPercent)
        turn = RIGHT_SIGN * lever(controller.sensor.rightPercent)
        if turn:
            # Limit both wheel speeds to 40% during any turn.
            f = forward * TURN_MAX / 100
            t = turn * TURN_MAX / 100
            left, right = f - t, f + t
            scale = TURN_MAX / max(TURN_MAX, abs(left), abs(right))
            target = (round(left * scale), round(right * scale))
        else:
            speed = round(forward * DRIVE_MAX / 100)
            target = (speed, speed)
        if target != last:
            if target == (0, 0):
                drive.movement_stop()
            else:
                drive.movement_move_tank(*target)
            last = target
finally:
    try:
        if drive.connected:
            drive.movement_stop()
    finally:
        try:
            if controller.connected:
                controller.disconnect()
        finally:
            if drive.connected:
                drive.disconnect()
