import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
import time
from hardware.stackchan import StackChan



page0 = None
lave0 = None
stackchan = None


def setup():
  global page0, lave0, stackchan

  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  page0 = m5ui.M5Page(bg_c=0xffffff)
  lave0 = m5ui.M5Label("Hola, soy momuro", x=56, y=109, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_24, parent=page0)

  page0.screen_load()
  stackchan = StackChan(i2c=1, uart=1)
  stackchan.set_servo_power(enable=True)
  stackchan.set_servo_angle(stackchan.SERVO_ID_X, 30, 1000, 0)
  time.sleep(2)
  stackchan.set_servo_angle(stackchan.SERVO_ID_X, -30, 1000, 0)
  time.sleep(2)
  stackchan.set_servo_angle(stackchan.SERVO_ID_X, 0, 1000, 0)


def loop():
  global page0, lave0, stackchan
  M5.update()


if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      m5ui.deinit()
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")
