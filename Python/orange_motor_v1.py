import legoeducation as le

# Enter the connection card details for each device.
MOTOR_CARD = (le.LEGO_COLOR_AZURE, "YOUR_SERIAL")
SENSOR_CARD = (le.LEGO_COLOR_AZURE, "YOUR_SERIAL")
SPEED = 50  # Adjustable: 0 to 100 percent.
DIRECTION = le.MOTOR_MOVE_DIRECTION_CLOCKWISE

motor = le.SingleMotor()
sensor = le.ColorSensor()

try:
    motor.connect(card_color=MOTOR_CARD[0], card_serial=MOTOR_CARD[1])
    if not motor.connected:
        raise RuntimeError("Single Motor not connected")
    motor.motor_set_end_state(le.MOTOR_END_STATE_HOLD)
    motor.motor_stop()
    sensor.connect(card_color=SENSOR_CARD[0], card_serial=SENSOR_CARD[1])
    if not sensor.connected:
        raise RuntimeError("Color Sensor not connected")
    running = False
    while motor.connected and sensor.connected:
        orange = sensor.sensor.color == le.LEGO_COLOR_ORANGE
        if orange != running:
            if orange:
                motor.motor_run(direction=DIRECTION, speed=max(0, min(100, SPEED)))
            else:
                motor.motor_stop()
            running = orange
finally:
    try:
        if motor.connected:
            motor.motor_stop()
    finally:
        try:
            if sensor.connected:
                sensor.disconnect()
        finally:
            if motor.connected:
                motor.disconnect()
