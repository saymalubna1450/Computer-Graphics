import OpenGL.GL as GL
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
from random import randint
import math


W_Width, W_Height = 1000, 1000
centerX, centerY = W_Width / 2, W_Height / 2

global posX, drop, speed, day_night_shift

posX = 0
drop = 0
speed = 0.5
day_night_shift = 0

def draw_triangle(p_1, h, w, border, color = (0, 0, 0)):
    p_2 = (p_1[0] + w/2, p_1[1] + h) #top
    p_3 = (p_1[0] + w, p_1[1]) #bottomright
    glLineWidth(border)
    glColor3f(0 + day_night_shift, 0 +day_night_shift, 0 + day_night_shift)
    glBegin(GL_LINE_LOOP)
    glVertex2f(*p_1)
    glVertex2f(*p_2)
    glVertex2f(*p_3)
    glEnd()

def draw_bottom(p_1, h, w, border, color = (0, 0, 0)):
   p_2 = (p_1[0], p_1[1] + h)  #topleft
   p_3 = (p_1[0] + w, p_1[1] + h) #topright
   p_4 = (p_1[0] + w, p_1[1])  #bottomright
   glLineWidth(border)
   glColor3f(0 + day_night_shift, 0 + day_night_shift, 0 + day_night_shift)
   glBegin(GL_LINE_LOOP)
   glVertex2f(*p_1)
   glVertex2f(*p_2)
   glVertex2f(*p_3)
   glVertex2f(*p_4)
   glEnd()

def draw_knob(x, y, s):
    glPointSize(s)  
    glColor3f(0 + day_night_shift, 0 + day_night_shift, 0 + day_night_shift)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def rain_drop(x, y, size):
   glLineWidth(size)
   glBegin(GL_LINES)
   glColor3f(0 + day_night_shift, 0 + day_night_shift, 0 + day_night_shift) 
   glVertex2f(x + posX, y)
   glVertex2f(x, y + 30)
   glEnd()

def keyboardListener(key, x, y):
   global day_night_shift
   if key == b'n':
       day_night_shift += 0.1
       print("night")
   if key == b'd':
       day_night_shift -= 0.1
       print("day")
   glutPostRedisplay()


def specialKeyListener(key, x, y):
   global speed, posX
   if key == GLUT_KEY_UP:
       speed*= 2
       print("Speed Increased")
   elif key == GLUT_KEY_DOWN:
       speed/= 2
       print("Speed Decreased")
   elif key == GLUT_KEY_RIGHT:
       posX += 1
   elif key == GLUT_KEY_LEFT:
       posX -= 1
   glutPostRedisplay()
   

def display():
   glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
   glClearColor(1.0 - day_night_shift, 1.0 - day_night_shift, 1.0 - day_night_shift, 0.0)
   glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
   glMatrixMode(GL_MODELVIEW)
   glLoadIdentity()
   gluLookAt(0, 0, 200,    0, 0, 0,    0, 1, 0)
   glMatrixMode(GL_MODELVIEW)

   #for rain
   for k in range(50):
       if k % 2 == 0:
           count = 0
       else:
           count = 10
           
       for i in range(-500 + count, 500 + count, 20):
           rain_drop(i, 0 + (k * 20) - drop, 2)

   draw_triangle((-70, 0), 80, 200, 10)
   draw_bottom((-70, -140), 140, 200, 10)
   draw_bottom((-50, -140), 100, 40, 2)
   draw_bottom((50, -70), 40, 50, 2)
   draw_knob(-40, -70, 10)

   glutSwapBuffers()

def animate():
   # //codes for any changes in Models, Camera
   glutPostRedisplay()
   global drop
   drop = (drop + speed) % 200

def init():
   # //clear the screen
   glClearColor(0, 0, 0, 0)
   # //load the PROJECTION matrix
   glMatrixMode(GL_PROJECTION)
   # //initialize the matrix
   glLoadIdentity()
   # //give PERSPECTIVE parameters
   gluPerspective(104, 1,  1,  1000.0)
   # **(important)**aspect ratio that determines the field of view in the X direction (horizontally). The bigger this angle is, the more you can see of the world - but at the same time, the objects you can see will become smaller.
   # //near distance
   # //far distance

glutInit()
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0) # //Depth, Double buffer, RGB color
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)

# glutCreateWindow("My OpenGL Program")
wind = glutCreateWindow(b"OpenGL Coding Practice")
init()

glutDisplayFunc(display)  # display callback function
glutIdleFunc(animate) # what you want to do in the idle time (when no drawing is occuring)

glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)
glutMainLoop()  # The main loop of OpenGL