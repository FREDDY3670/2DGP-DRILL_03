from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')
x = 400
y = 90
triangle_move = 1
angle = 450
triangle = False
circle = False

while(True):
    character.draw_now(x,y)
    grass.draw_now(400, 30)
    if not triangle and not circle:
        if (x <= 790 and y == 90):
            x = x + 2
            if (x == 400 and y == 90):
                triangle = True
            delay(0.01)
        if (x == 790 and y <= 560):
            y = y + 2
            delay(0.01)
        if (x >= 20 and y == 560):
            x = x - 2
            delay(0.01)
        if (x == 20 and y >= 90):
            y = y - 2
            delay(0.01)
    elif triangle and not circle:
        if (triangle_move == 1):
            if (x >= 790):
                triangle_move = 2
            x += 2
            delay(0.01)
        elif (triangle_move == 2):
            if (y >= 560):
                triangle_move = 3
            x -= 1.65
            y += 2
            delay(0.01)
        elif (triangle_move == 3):
            if (y <= 90):
                triangle_move = 4
            x -= 1.65
            y -= 2
            delay(0.01)
        elif (triangle_move == 4):
            if (x >= 400):
                triangle = False
                circle = True
                triangle_move = 1
            x += 2
            delay(0.01)
    elif not triangle and circle:
        if angle <= 90:
            circle = False
            x,y = 400,90
            angle = 450
        else:
            cx = 405
            cy = 325
            r = 235
            radian = math.radians(angle)
            x = cx + r * math.cos(radian)
            y = cy + r * math.sin(radian)
            angle = angle - 5
            delay(0.05)
    clear_canvas_now()
close_canvas()