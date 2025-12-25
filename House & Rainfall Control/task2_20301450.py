from OpenGL.GL import *
from OpenGL.GLUT import *
import random
import sys

glutInit(sys.argv)
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"magicbox")

Width = 500
Height = 500
Points = []
Point_Radius = 5
point_Speed = 0.00001
freeze = False
blink = False

def generate_point(x, y):
   color = (random.random(), random.random(), random.random())
   bgcolor = (0, 0, 0)
   
   if random.random() < 0.5:
       direction_x = 1
   else:
       direction_x = -1
       

   if random.random() < 0.5:
       direction_y = 1
   else:
       direction_y = -1
       

   Points.append((x, y, direction_x, direction_y, color, bgcolor))

def mouseListener(button, state, x, y):
   global freeze, blink, point_Speed
   if not freeze:
       if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
           x = (x / Width - 0.5) * 2
           y = (0.5 - y / Height) * 2
           generate_point(x, y)
       if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
           blink = True

def specialKeyListener(key, x, y):
   global point_Speed, freeze
   if freeze == False:
       if key == GLUT_KEY_UP:
           point_Speed *= 2
       elif key == GLUT_KEY_DOWN:
           point_Speed /= 2

def keyboard(key, x, y):
   global freeze
   if key == b' ':
       freeze = not freeze

def draw_points():
   glEnable(GL_POINT_SMOOTH)
   glPointSize(Point_Radius)
   glBegin(GL_POINTS)
   for x, y, _, _, color, sc in Points:
       glColor3f(*color)
       glVertex2f(x, y)
   glEnd()

def move_points():
   global point_Speed, freeze
   if not freeze:
       if blink == False:
           for i in range(len(Points)):
               x, y, dx, dy, _, sc = Points[i]
               x += dx * point_Speed
               y += dy * point_Speed
               Points[i] = (x, y, dx, dy, _, sc)
       else:
           for i in range(len(Points)):
               x, y, dx, dy, _, sc = Points[i]
               x += dx * point_Speed
               y += dy * point_Speed
               Points[i] = (x, y, dx, dy, sc, _)

def display():
   glClear(GL_COLOR_BUFFER_BIT)
   draw_points()
   glutSwapBuffers()
   move_points()
   glutPostRedisplay()

glClearColor(0.0, 0.0, 0.0, 0.0)
glOrtho(-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)
glutDisplayFunc(display)	#display callback function

glutKeyboardFunc(keyboard)
glutSpecialFunc(specialKeyListener)
glutMouseFunc(mouseListener)

glutMainLoop()		#The main loop of OpenGL