import turtle
import random
import time

# Screen setup
wn = turtle.Screen()
wn.title("🏃 Jump_Oi_Jump")
wn.bgcolor("skyblue")
wn.setup(width=800, height=400)
wn.tracer(0)

# Player
player = turtle.Turtle()
player.shape("square")
player.color("green")
player.penup()
player.goto(-300, -120)

player.dy = 0
gravity = -0.8
jumping = False

# Ground
ground = turtle.Turtle()
ground.hideturtle()
ground.penup()
ground.goto(-400, -140)
ground.pendown()
ground.forward(800)

# Obstacles
obstacles = []

for i in range(3):
    obs = turtle.Turtle()
    obs.shape("square")
    obs.color("red")
    obs.penup()
    obs.goto(300 + i * 250, -120)
    obstacles.append(obs)

# Score
score = 0
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(0, 150)
score_pen.write("Score: 0", align="center",
                font=("Arial", 20, "bold"))

# Jump function
def jump():
    global jumping
    if not jumping:
        player.dy = 15
        jumping = True

wn.listen()
wn.onkeypress(jump, "space")

# Main game loop
game_over = False

while not game_over:
    wn.update()
    time.sleep(0.02)

    # Apply gravity
    player.dy += gravity
    y = player.ycor() + player.dy

    if y <= -120:
        y = -120
        player.dy = 0
        jumping = False

    player.sety(y)

    # Move obstacles
    for obs in obstacles:
        obs.setx(obs.xcor() - 8)

        if obs.xcor() < -400:
            obs.setx(random.randint(400, 700))
            score += 1

            score_pen.clear()
            score_pen.write(f"Score: {score}",
                            align="center",
                            font=("Arial", 20, "bold"))

        # Collision detection
        if player.distance(obs) < 25:
            game_over = True

# Game Over
score_pen.goto(0, 0)
score_pen.write("GAME OVER",
                align="center",
                font=("Arial", 30, "bold"))

wn.mainloop()
