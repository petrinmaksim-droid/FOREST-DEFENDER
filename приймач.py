def on_received_number(receivedNumber):
    if receivedNumber == 1:
        pins.digital_write_pin(DigitalPin.P1, 1)
        basic.show_number(1)
        FireAlarm()
    elif receivedNumber == 2:
        pins.digital_write_pin(DigitalPin.P0, 1)
        basic.show_number(2)
        FireAlarm()
    elif receivedNumber == 0:
        basic.show_leds("""
            . . . . .
            . . . . .
            . . . . .
            . . . . .
            . . . . .
            """)
        pins.digital_write_pin(DigitalPin.P0, 0)
        pins.digital_write_pin(DigitalPin.P1, 0)
radio.on_received_number(on_received_number)

def FireAlarm():
    for index in range(2):
        basic.show_leds("""
            # # # # #
            # . . . #
            # . . . #
            # . . . #
            # # # # #
            """)
        music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
            music.PlaybackMode.UNTIL_DONE)
        basic.show_leds("""
            . . . . .
            . # # # .
            . # . # .
            . # # # .
            . . . . .
            """)
        music.play(music.tone_playable(440, music.beat(BeatFraction.WHOLE)),
            music.PlaybackMode.UNTIL_DONE)
    basic.clear_screen()
radio.set_group(1)
pins.digital_write_pin(DigitalPin.P0, 0)
pins.digital_write_pin(DigitalPin.P1, 0)
