temp = 0
humi = 0
Fire = 0
radio.set_group(1)

def on_forever():
    global Fire, humi, temp
    Fire = pins.digital_read_pin(DigitalPin.P0)
    humi = dht11_dht22.read_data(dataType.HUMIDITY)
    temp = dht11_dht22.read_data(dataType.TEMPERATURE)
    if Fire == 0:
        radio.send_number(2)
    else:
        radio.send_number(0)
    makerbit.connect_lcd(39)
    dht11_dht22.query_data(DHTtype.DHT11, DigitalPin.P16, True, False, True)
    dht11_dht22.select_temp_type(tempType.CELSIUS)
    makerbit.show_string_on_lcd1602("Temp:", makerbit.position1602(LcdPosition1602.POS1), 16)
    makerbit.show_string_on_lcd1602("" + str(dht11_dht22.read_data(dataType.TEMPERATURE)),
        makerbit.position1602(LcdPosition1602.POS6),
        16)
    makerbit.show_string_on_lcd1602("Humi:", makerbit.position1602(LcdPosition1602.POS17), 32)
    makerbit.show_string_on_lcd1602("" + str(dht11_dht22.read_data(dataType.HUMIDITY)),
        makerbit.position1602(LcdPosition1602.POS22),
        32)
    basic.pause(1000)
basic.forever(on_forever)
