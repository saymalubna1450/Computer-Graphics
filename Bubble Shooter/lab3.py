from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import math

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 1000
shooter_radius = 10
circle_radius = 30
shooter_speed = 10
shooter_x = SCREEN_WIDTH / 2
shooter_y = shooter_radius + 5

shots = []
falling_circles = []
game_over = False

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    d = 1 - r
    glBegin(GL_POINTS)
    while x <= y:
        # 8-way symmetry
        glVertex2i(xc + x, yc + y)
        glVertex2i(xc - x, yc + y)
        glVertex2i(xc + x, yc - y)
        glVertex2i(xc - x, yc - y)
        glVertex2i(xc + y, yc + x)
        glVertex2i(xc - y, yc + x)
        glVertex2i(xc + y, yc - x)
        glVertex2i(xc - y, yc - x)
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
    glEnd()

#circle
def draw_circle(x, y, radius):
    midpoint_circle(int(x), int(y), int(radius))

#shooter
def move_shooter(direction):
    global shooter_x
    if direction == 'LEFT' and shooter_x - shooter_radius > 0:
        shooter_x -= shooter_speed
    elif direction == 'RIGHT' and shooter_x + shooter_radius < SCREEN_WIDTH:
        shooter_x += shooter_speed

#shot
def fire_shot():
    shots.append([shooter_x, shooter_y + shooter_radius])

#falling circle
def add_falling_circle():
    falling_circles.append([random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT])

#move falling circles and handle collisions
def move_falling_circles():
    global game_over
    for circle in falling_circles:
        circle[1] -= 1
        if circle[1] < 0:
            falling_circles.remove(circle)

#move shots and check for collisions
def move_shots():
    global game_over
    for shot in shots:
        shot[1] += 5
        if shot[1] > SCREEN_HEIGHT:
            shots.remove(shot)
        for circle in falling_circles:
            dx = shot[0] - circle[0]
            dy = shot[1] - circle[1]
            distance = math.sqrt(dx**2 + dy**2)
            if distance < circle_radius:
                falling_circles.remove(circle)
                shots.remove(shot)
                break

def display():
    global game_over
    glClear(GL_COLOR_BUFFER_BIT)

    if not game_over:                                
        glColor3f(1.0, 1.0, 1.0)                        
        draw_circle(shooter_x, shooter_y, shooter_radius)
        
        glColor3f(0.0, 1.0, 1.0)
        for circle in falling_circles:
            draw_circle(circle[0], circle[1], circle_radius)

        glColor3f(1.0, 1.0, 0.0)
        for shot in shots:
            draw_circle(shot[0], shot[1], 5)

        if random.random() < 0.02:
            add_falling_circle()

        move_falling_circles()
        move_shots()

    glFlush()


def keyboard(key, x, y):
    if key == b'a':  
        move_shooter('LEFT')
    elif key == b'd':  
        move_shooter('RIGHT')
    elif key == b' ':  
        fire_shot()


def timer(value):               #update display
    glutPostRedisplay()
    glutTimerFunc(10, timer, 0) 

def init_glut():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(SCREEN_WIDTH, SCREEN_HEIGHT)
    glutCreateWindow(b"Bubble Shooter")
    glClearColor(0.0, 0.0, 0.0, 1.0)
    gluOrtho2D(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT)

if __name__ == "__main__":
    init_glut()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutTimerFunc(0, timer, 0)
    glutMainLoop()
