import turtle
import random
import time


# Window setup


window = turtle.Screen()
window.title("Plane Collect and Dodge Game")         
window.bgcolor("black")                               
window.setup(width=800, height=600)                   # My note: make sure it does not land on goood guy. 
window.tracer(0)                                     

# Limts to set the player.
LEFT_LIMIT = -390
RIGHT_LIMIT = 390
TOP_LIMIT = 290
BOTTOM_LIMIT = -290


# PLAYER (GOOD GUY PLANE)
# Rubric: Player Movement (15 pts)
#   - Player starts in the center of the screen.
#   - Player can move up, down, left, and right using keys.

player = turtle.Turtle()
player.shape("arrow")          
player.shapesize(1, 2)         
player.color("white")
player.penup()
player.goto(0, 0)              #bad guy is right on top of good guy. Need to make adjustements to let the gamge start. .
player.speed(0)
player.setheading(90)         


# EXTRA CREDIT: PLAYER NAME
# Rubric Extra: Ask for player name + use it with scores

player.name = turtle.textinput("Name", "What is your name?")
if not player.name:
    player.name = "Player"     # My note: Default name if left blank.

player.score = 0               # My note: Score goes up when I collect items.


# COLLECTION ITEMS (COINS/FUEL)
# Rubric: Collection Items (10 pts)
#   - Items exist.
#   - Items are worth points.
#   - Score increases when items are collected.

items = []
for _ in range(5):             # 5 items to collect.
    item = turtle.Turtle()
    item.shape("circle")
    item.color("yellow")
    item.penup()
    item.goto(
        random.randint(LEFT_LIMIT, RIGHT_LIMIT),
        random.randint(BOTTOM_LIMIT, TOP_LIMIT),
    )
    items.append(item)         # My note: Add items to a list so I can check for collisions.


# ENEMY PLANE (BAD GUY)
# Rubric: Bad Guy Chases Player (10 pts)
#   - There is a bad guy.
#   - The bad guy chases the player.
#   - If the bad guy touches the player, the game ends and "GAME OVER" is printed.

bad_guy = turtle.Turtle()
bad_guy.shape("triangle")      # My note: Triangle shape for the enemy plane.
bad_guy.shapesize(1.5, 2)      # My note: Make it a bit larger than my plane.
bad_guy.color("red")
bad_guy.penup()

# start the bad guy FAR AWAY from me on purpose
# so the game does NOT end right away at the start.
bad_guy.goto(RIGHT_LIMIT - 50, TOP_LIMIT - 50)

bad_guy.speed(0)

# This controls how fast the bad guy moves each frame.
# I keep it SLOW at the beginning so I have time to move (can increase each level).
bad_guy_step = 1


# Rubric: Time and Score (10 pts)
#   - Time is kept and shown.
#   - Score is kept and shown.

info = turtle.Turtle()
info.hideturtle()
info.penup()
info.color("white")
info.goto(LEFT_LIMIT, TOP_LIMIT)

# My note: First message tells how to start and what keys to use.
info.write(
    "You are the white plane.\n"
    "Click inside this window.\n"
    "Use arrow keys to fly.\n"
    "Collect yellow circles.\n"
    "Avoid the red enemy plane.",
    font=("Courier", 14, "normal")
)


# MY NOTES – PLAYER MOVEMENT CONTROLS
# Rubric: Player Movement (15 pts)
#   - Movement with arrow keys in all four directions.


def move_left():
    # My note: LEFT ARROW moves the plane left.
    x = player.xcor() - 20
    if x > LEFT_LIMIT:         # My note: Stay inside the left border.
        player.setx(x)

def move_right():
    # My note: RIGHT ARROW moves the plane right.
    x = player.xcor() + 20
    if x < RIGHT_LIMIT:        # My note: Stay inside the right border.
        player.setx(x)

def move_up():
    # My note: UP ARROW moves the plane up.
    y = player.ycor() + 20
    if y < TOP_LIMIT:          # My note: Stay inside the top border.
        player.sety(y)

def move_down():
    # My note: DOWN ARROW moves the plane down.
    y = player.ycor() - 20
    if y > BOTTOM_LIMIT:       # My note: Stay inside the bottom border.
        player.sety(y)

# My note: Connect the keys to the move functions (Rubric: player controls).
window.onkeypress(move_left, "Left")
window.onkeypress(move_right, "Right")
window.onkeypress(move_up, "Up")
window.onkeypress(move_down, "Down")
window.listen()


# GAME LOOP FUNCTION
# Rubric: game_loop() (10 pts)
#   - The game runs inside a game_loop() function.
#   - game_loop() is called after "if __name__ == '__main__':"


def game_loop():
    # This variable keeps the loop running until the game is over.
    global bad_guy_step
    game_running = True

    while game_running:

    
        # BAD GUY CHASES PLAYER
        # Rubric: Bad guy chases the player.
        # -------------------------
        bx, by = bad_guy.xcor(), bad_guy.ycor()
        px, py = player.xcor(), player.ycor()

        # This moves the mpves the bad guy slowly toward the player's x and y.
        if px > bx:
            bad_guy.setx(bx + bad_guy_step)
        if px < bx:
            bad_guy.setx(bx - bad_guy_step)
        if py > by:
            bad_guy.sety(by + bad_guy_step)
        if py < by:
            bad_guy.sety(by - bad_guy_step)

        
        # CHECK IF BAD GUY CATCHES PLAYER
        # Rubric: If bad guy touches player, print "GAME OVER" and end game.
        
        if player.distance(bad_guy) < 20:
            info.clear()
            info.write("GAME OVER", font=("Courier", 36, "bold"))
            game_running = False
            break

        
        # CHECK IF PLAYER COLLECTS ITEMS
        # Rubric: Collection Items (10 pts)
        #   - Items add to score and are removed.
        
        for item in items[:]:   # My note: Use a copy of the list so I can remove items safely.
            if player.distance(item) < 20:
                item.goto(1000, 1000)  # My note: Move item far off the screen.
                items.remove(item)
                player.score += 10     # My note: Add 10 points to my score.

        
        # NEXT LEVEL: ALL ITEMS COLLECTED
        # Rubric: Next Level (5 pts)
        #   - After all items are collected, spawn new items and make game harder.
    
        if not items:           # My note: If the list is empty, I collected all items.
            for _ in range(5):
                new_item = turtle.Turtle()
                new_item.shape("circle")
                new_item.color("yellow")
                new_item.penup()
                new_item.goto(
                    random.randint(LEFT_LIMIT, RIGHT_LIMIT),
                    random.randint(BOTTOM_LIMIT, TOP_LIMIT),
                )
                items.append(new_item)

            bad_guy_step += 1   # My note: Each new level the bad guy gets faster.

        
        # UPDATE TIME AND SCORE ON SCREEN
        # Rubric: Time and Score (10 pts)
        #   - Time is kept.
        #   - Score is kept.
        
        elapsed = int(time.time() - start_time)
        info.clear()
        info.write(
            f"Pilot: {player.name}   Score: {player.score}   Time: {elapsed}s",
            font=("Courier", 18, "normal")
        )

        # My note: Redraw everything on the screen.
        window.update()

        # My note: Small pause so the game is not too fast (and bad guy feels slow).
        time.sleep(0.03)        # around 30 frames per second


# MY NOTES – SAVE SCORE TO A FILE
# Rubric Extra: Save player name and scores in a text file.


def save_score():
    elapsed = int(time.time() - start_time)
    try:
        with open("scores.txt", "a") as f:
            f.write(f"{player.name},{player.score},{elapsed}\n")
    except:
        # My note: If something goes wrong with the file, just skip saving.
        pass


# MY NOTES – SHOW HIGH SCORES
# Rubric Extra: High score screen with past players’ scores.


def show_high_scores():
    info.goto(LEFT_LIMIT, TOP_LIMIT - 40)
    info.clear()
    info.write("High Scores", font=("Courier", 18, "bold"))

    try:
        with open("scores.txt") as f:
            scores = f.readlines()
    except:
        scores = []

    # My note: Show last 5 scores (or fewer if file is smaller).
    for idx, line in enumerate(scores[-5:]):
        info.goto(LEFT_LIMIT, TOP_LIMIT - 70 - 20 * idx)
        info.write(line.strip(), font=("Courier", 16, "normal"))


# MY NOTES – MAIN ENTRY POINT
# Rubric: Use game_loop() and call it from here.


if __name__ == "__main__":
    # My note: Start the timer right before starting the game loop.
    start_time = time.time()

    # My note: Run the main game (Rubric: game_loop function required).
    game_loop()

    # My note: When game_loop ends, the game is over.
    save_score()        # Extra credit: write name, score, and time to a text file.
    show_high_scores()  # Extra credit: show high scores on the screen.

    turtle.done()       # My note: Keep window open until I close it.


