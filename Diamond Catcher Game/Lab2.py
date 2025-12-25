from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import sys

# Constants
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
DIAMOND_SIZE = 20
CATCHER_WIDTH = 60
CATCHER_HEIGHT = 10
WHITE = (1.0, 1.0, 1.0)
RED = (1.0, 0.0, 0.0)

# Global variables
catcher_x = SCREEN_WIDTH // 2 - CATCHER_WIDTH // 2
catcher_y = 10
diamond_x = random.randint(0, SCREEN_WIDTH - DIAMOND_SIZE)
diamond_y = SCREEN_HEIGHT - DIAMOND_SIZE
diamond_speed = 1
catcher_speed = 20
score = 0
game_over = False

# Draw a line (simple version, works for all lines)
def draw_line(x1, y1, x2, y2, color):
    glColor3f(*color)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()

# Draw diamond
def draw_diamond(x, y, color):
    draw_line(x, y, x + DIAMOND_SIZE // 2, y + DIAMOND_SIZE // 2, color)
    draw_line(x + DIAMOND_SIZE // 2, y + DIAMOND_SIZE // 2, x + DIAMOND_SIZE, y, color)
    draw_line(x + DIAMOND_SIZE, y, x + DIAMOND_SIZE // 2, y - DIAMOND_SIZE // 2, color)
    draw_line(x + DIAMOND_SIZE // 2, y - DIAMOND_SIZE // 2, x, y, color)

# Draw catcher
def draw_catcher(x, y, color):
    draw_line(x, y, x + CATCHER_WIDTH, y, color)
    draw_line(x, y + CATCHER_HEIGHT, x + CATCHER_WIDTH, y + CATCHER_HEIGHT, color)
    draw_line(x, y, x, y + CATCHER_HEIGHT, color)
    draw_line(x + CATCHER_WIDTH, y, x + CATCHER_WIDTH, y + CATCHER_HEIGHT, color)

# Check if diamond is caught
def is_caught(catcher_x, catcher_y, diamond_x, diamond_y):
    return (catcher_x <= diamond_x <= catcher_x + CATCHER_WIDTH or
            catcher_x <= diamond_x + DIAMOND_SIZE <= catcher_x + CATCHER_WIDTH) \
           and (catcher_y <= diamond_y <= catcher_y + CATCHER_HEIGHT or
                catcher_y <= diamond_y - DIAMOND_SIZE <= catcher_y + CATCHER_HEIGHT)

# Display function
def display():
    global diamond_x, diamond_y, diamond_speed, score, game_over

    glClear(GL_COLOR_BUFFER_BIT)

    if not game_over:
        diamond_y -= diamond_speed

    draw_catcher(catcher_x, catcher_y, WHITE)
    draw_diamond(diamond_x, diamond_y, WHITE)

    if is_caught(catcher_x, catcher_y, diamond_x, diamond_y):
        score += 1
        diamond_x = random.randint(0, SCREEN_WIDTH - DIAMOND_SIZE)
        diamond_y = SCREEN_HEIGHT - DIAMOND_SIZE
        diamond_speed += 0.5
    elif diamond_y < 0:
        game_over = True

    if game_over:
        glColor3f(*RED)
        glRasterPos2f(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2)
        for ch in "Game Over":
            glutBitmapCharacter(GLUT_BITMAP_TIMES_ROMAN_24, ord(ch))

    glutSwapBuffers()

# Update function
def update(value):
    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# Keyboard input
def special_keys(key, x, y):
    global catcher_x, game_over

    if game_over:
        return

    if key == GLUT_KEY_LEFT and catcher_x > 0:
        catcher_x -= catcher_speed
    elif key == GLUT_KEY_RIGHT and catcher_x < SCREEN_WIDTH - CATCHER_WIDTH:
        catcher_x += catcher_speed

# Init OpenGL
def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT)
    glMatrixMode(GL_MODELVIEW)

# Main
def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(SCREEN_WIDTH, SCREEN_HEIGHT)
    glutCreateWindow(b"Catch the Diamonds")
    init()
    glutDisplayFunc(display)
    glutSpecialFunc(special_keys)
    glutTimerFunc(16, update, 0)
    glutMainLoop()

if __name__ == "__main__":
    main()
