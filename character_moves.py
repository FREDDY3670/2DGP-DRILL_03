from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')
x = 400
y = 90
triangle = False
circle = False

character.draw_now(x,y)
grass.draw_now(400, 30)
delay(0.5)
close_canvas()