from p5 import *
import random

bird_y = 300
bird_velocity = 0
gravity = 0.5

def setup():
    size(600, 600)
    no_stroke()

def draw():
    global bird_y, bird_velocity
   
    background(135,206,235)
    bird_velocity += gravity
    bird_y += bird_velocity # updates the bird's position based on velocity

    ellipse(200, bird_y, 40,40)

    def keyPressed():
        global bird_velocity
        if keyPressed == ' ':
            bird_velocity =- 8

run()