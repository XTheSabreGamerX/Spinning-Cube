# Matias, Juan Carlos T. IT701A
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

pygame.display.set_caption("05 Lab 1 - Matias, Juan Carlos T.")

display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

glEnable(GL_DEPTH_TEST)
gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)

x_move = 0
y_move = 0
z_move = -5
rotation_angle = 0

# Square Shape
def draw_square():
    glBegin(GL_LINES)
    glVertex3f(-0.5, 0.5, 0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(-0.5, 0.5, 0.5)
    glEnd()

# Cube Shape
def draw_cube():
    vertices = [
        (1, 1, 1),
        (1, 1, -1),
        (1, -1, -1),
        (1, -1, 1),
        (-1, 1, 1),
        (-1, -1, -1),
        (-1, -1, 1),
        (-1, 1, -1),
    ]

    faces = [
        (0, 3, 4), (3, 6, 4),
        (1, 2, 7), (2, 5, 7),
        (4, 6, 7), (6, 5, 7),
        (0, 1, 2), (0, 2, 3),
        (0, 1, 4), (1, 4, 7),
        (2, 3, 5), (3, 5, 6),
    ]
    
    '''
     colors = [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 0),
        (0, 1, 1),
        (1, 0, 1),
    ]
    '''

    glBegin(GL_TRIANGLES)
    for i in range(0, len(faces), 2):
        #glColor3f(*colors[i // 2]) 
        for j in range(2):
            for vertex in faces[i + j]:
                glVertex3fv(vertices[vertex])
    glEnd()
    
# Draw Multiple Cubes  
def draw_object(rotation_angle):
    glPushMatrix()
    glRotatef(180, 0, 1, 0)
    glRotatef(35, 1, 0, 0)
    glRotatef(-50, 0, 1, 0)
    glColor3f(1.0, 0.7, 0.8)
    glTranslatef(0.0, 0.0, 0.0)
    glScalef(0.5, 0.5, 0.5)
    glRotatef(rotation_angle, 1, 1, 1)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glRotatef(180, 0, 1, 0)
    glRotatef(35, 1, 0, 0)
    glRotatef(-50, 0, 1, 0)
    glColor3f(1.0, 0.5, 0.7)
    glTranslatef(0.3, 0.3, 0.3)
    glScalef(0.7, 0.7, 0.7)
    glRotatef(rotation_angle, 1, 1, 1)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glRotatef(180, 0, 1, 0)
    glRotatef(35, 1, 0, 0)
    glRotatef(-50, 0, 1, 0)
    glColor3f(1.0, 0.3, 0.6)
    glTranslatef(0.6, 0.6, 0.6)
    glScalef(0.9, 0.9, 0.9)
    glRotatef(rotation_angle, 1, 1, 1)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glRotatef(180, 0, 1, 0)
    glRotatef(35, 1, 0, 0)
    glRotatef(-50, 0, 1, 0)
    glColor3f(0.9, 0.2, 0.5)
    glTranslatef(0.9, 0.9, 0.9)
    glScalef(1.1, 1.1, 1.1)
    glRotatef(rotation_angle, 1, 1, 1)
    draw_cube()
    glPopMatrix()

# Draws the shape
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()        
            
        #if event.type == pygame.KEYDOWN:
            #if event.key == pygame.K_a:  # Move left
                #x_move -= 1
            #if event.key == pygame.K_d:  # Move right
                #x_move += 1
            #if event.key == pygame.K_w:  # Move up
                #y_move += 1
            #if event.key == pygame.K_s:  # Move down
                #y_move -= 1
            #if event.key == pygame.K_q:  # Move forward
                #z_move += 1
            #if event.key == pygame.K_e:  # Move backward
                #z_move -= 1
                
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    rotation_angle += 1
    
    glPushMatrix()
    glTranslatef(0.0, 0.0, -8.0)
    draw_object(rotation_angle)
    glPopMatrix()

    pygame.display.flip()
    pygame.time.wait(15)