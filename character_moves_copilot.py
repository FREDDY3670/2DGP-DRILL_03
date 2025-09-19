from pico2d import *
import math

open_canvas(800, 600)

class Character:
    def __init__(self):
        self.x, self.y = 400, 90
        self.state = 'rectangle'
        self.rect_points = [(790, 90), (790, 560), (10, 560), (10, 90), (400, 90)]
        self.rect_index = 0
        self.tri_points = [(790, 90), (400, 560), (10, 90), (400, 90)]
        self.tri_index = 0
        self.circle_center = (405, 325)
        self.circle_radius = 235
        self.circle_angle = 0
        self.image = load_image('character.png')

    def update(self):
        if self.state == 'rectangle':
            next_point = self.rect_points[self.rect_index]
            dx, dy = next_point[0] - self.x, next_point[1] - self.y
            dist = math.hypot(dx, dy)
            if dist < 5:
                self.x, self.y = next_point
                self.rect_index += 1
                if self.rect_index == len(self.rect_points):
                    self.state = 'triangle'
                    self.x, self.y = 400, 90
                    self.tri_index = 0
                    self.rect_index = 0
            else:
                self.x += dx / dist * 5
                self.y += dy / dist * 5

        elif self.state == 'triangle':
            next_point = self.tri_points[self.tri_index]
            dx, dy = next_point[0] - self.x, next_point[1] - self.y
            dist = math.hypot(dx, dy)
            if dist < 5:
                self.x, self.y = next_point
                self.tri_index += 1
                if self.tri_index == len(self.tri_points):
                    self.state = 'circle'
                    self.x, self.y = 400, 560
                    self.circle_angle = 0
                    self.tri_index = 0
            else:
                self.x += dx / dist * 5
                self.y += dy / dist * 5

        elif self.state == 'circle':
            self.circle_angle += 0.05
            self.x = self.circle_center[0] + self.circle_radius * math.cos(-self.circle_angle + math.pi / 2)
            self.y = self.circle_center[1] + self.circle_radius * math.sin(-self.circle_angle + math.pi / 2)
            if self.circle_angle >= 2 * math.pi:
                self.state = 'rectangle'
                self.x, self.y = 400, 90
                self.rect_index = 0

    def draw(self):
        self.image.draw(self.x, self.y)

grass = load_image('grass.png')
character = Character()

while True:
    clear_canvas()
    grass.draw(400, 30)
    character.update()
    character.draw()
    update_canvas()
    delay(0.01)
    for event in get_events():
        if event.type == SDL_QUIT:
            close_canvas()
            exit()