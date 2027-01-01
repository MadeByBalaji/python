import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

class AttitudeIndicator3D:
    def __init__(self):
        pygame.init()
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height), DOUBLEBUF | OPENGL)
        pygame.display.set_caption('Attitude Indicator 3D')
        gluPerspective(45, (self.screen_width / self.screen_height), 0.1, 50.0)
        glTranslatef(0.0, 0.0, -5)

        self.pitch = 0
        self.roll = 0
        self.yaw = 0

    def draw_horizon(self):
        glLineWidth(3)
        glBegin(GL_LINES)
        glColor3fv(WHITE)
        glVertex3f(-1, 0, 0)
        glVertex3f(1, 0, 0)
        glEnd()

    def draw_aircraft(self):
        glPushMatrix()
        glRotatef(-self.roll, 0, 0, 1)
        glRotatef(self.pitch, 1, 0, 0)
        glTranslatef(0, 0, -2)
        glColor3fv(GREEN)
        glBegin(GL_TRIANGLES)
        glVertex3f(0, 0.1, 0)
        glVertex3f(-0.1, -0.1, 0)
        glVertex3f(0.1, -0.1, 0)
        glEnd()
        glPopMatrix()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            self.handle_events()
            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
            self.draw_horizon()
            self.draw_aircraft()
            pygame.display.flip()
            clock.tick(60)

if __name__ == "__main__":
    app = AttitudeIndicator3D()
    app.run()
