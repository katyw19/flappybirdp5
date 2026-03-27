from p5 import *
import random

bird = { #properties for the bird
    "x": 200,
    "y": 300,
    "size": 40,
    "velocity": 0
}
gravity = 0.5
width = 600
height = 600
pipe_settings = { #this is the properties of the pipe
    "width":80,
    "gap":140,
    "speed":3,
    "spacing":300
}

pipes = [] #this list holds the pipe dictionaries lol!
game_over = False
score = 0

def setup():
    size(600, 600) #i can set this to width and height
    width = 600
    height = 600
    no_stroke()
    reset_game()

def reset_game(): #this code is when "r" is pressed: the game restarts!! This is basically how it starts
    global pipes, bird, score, game_over
    pipes.clear()
    bird["y"] = 300
    bird["velocity"] = 0
    score = 0 #resets score!!
    game_over = False
    for i in range(3): #
        pipe = {
            "x": width + i * pipe_settings["spacing"],
            "gap_y": random_uniform(200,400),
            "passed": False
        }
        pipes.append(pipe)

def draw():
    global bird, score, game_over
   
    background(135,206,235)
    bird["velocity"] += gravity
    bird["y"] += bird["velocity"]# updates the bird's position based on velocity

    fill(255,255,0)
    ellipse((bird["x"], bird["y"]), bird["size"], bird["size"]) #creates bird

    fill(0)
    ellipse((bird["x"]+10,bird["y"]-5),8,8)#creates eye

    fill(255,165,0)
    triangle((bird["x"]+20,bird["y"]-5),(bird["x"]+20,bird["y"]+5),(bird["x"]+32,bird["y"])) #creates beak

    fill(34,139,34)
    for pipe in pipes:
        if not game_over:
            pipe["x"] -= pipe_settings["speed"]

        rect( #this is top pipe
            (pipe["x"],0),
            pipe_settings["width"],
            pipe["gap_y"] - pipe_settings["gap"] / 2
        )

        rect(#this is bottom pipe
            (pipe["x"], pipe["gap_y"] + pipe_settings["gap"] / 2),
            pipe_settings["width"],
            height
        )

        if pipe["x"] < -pipe_settings["width"]: #
            far_x = max(p["x"] for p in pipes)
            pipe["x"] = far_x + pipe_settings["spacing"]
            pipe["gap_y"] = random_uniform(200,400)
            pipe["passed"] = False
        if not pipe["passed"] and pipe ["x"] < bird["x"]:
            pipe["passed"] = True
            score += 1 #when the bird passes a tube, it increases the score
        bird_top = bird["y"] - bird["size"]/2
        bird_bottom = bird["y"] + bird["size"]/2
        pipel = pipe["x"] #CHECK COLLISION PART
        piper = pipe["x"] + pipe_settings["width"]
#checking the horizontal overlap ayy
        if (bird["x"] + bird["size"]/2 > pipel and bird["x"] - bird["size"]/2 < piper):
            gap_top = pipe["gap_y"] - pipe_settings["gap"]/2
            gap_bottom = pipe["gap_y"] + pipe_settings["gap"]/2

            if bird_top < gap_top or bird_bottom > gap_bottom:
                game_over = True

    if bird["y"] > height  or bird["y"] < 0: #this is the collsion if the bird goes off the screen
        game_over = True


    fill(0)
    text(f"Score:{score}",(20,30)) #string

    if game_over:
        text("GAME OVER",(230,300))
        text("Press r to restart",(210,350))

def key_pressed(event): #this just adds everything together: when you press space it jumps and r to reset!!!
    global game_over
    global bird_velocity
    if event.key == ' ':
        bird["velocity"] = -8
    if event.key == "r":
        reset_game()

#things to think about to add: clouds in the back moving backwards?? rules page before I start (321 countdown!!!)

run()