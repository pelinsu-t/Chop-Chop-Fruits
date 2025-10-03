"""
File: project.py
-----------------
This is a fruit ninja game for computers. The game is played with the mouse movements. The player initially has three
lives, each non-sliced fruits costs one live.
"""



from graphics import Canvas
import random
import time
#from playsound import playsound

IMAGE_SIZE = 50
DELAY = 0.01
Y_VELOCITY = 6


def main():
    canvas = Canvas()
    canvas.set_canvas_title("Final Project")

    # creates the background
    x = canvas.get_canvas_width()
    y = canvas.get_canvas_height()
    canvas.create_image_with_size(0, 0, x, y, "images/bg.png")
    text = canvas.create_text(x/2, y/2, "CLICK TO START PLAYING")
    canvas.set_font(text, 'papyrus', 50)
    canvas.set_color(text, 'green2')

    # starts the game
    canvas.wait_for_click()
    canvas.delete(text)
    create_fruits(canvas)
    canvas.mainloop()


# This function creates fruits at the top of the canvas at a random x value and moves them to the bottom.
def create_fruits(canvas):
    score = 0
    lives = 5
    fruits = []
    width = canvas.get_canvas_width()

    score_count = canvas.create_text(120, 20, "CURRENT SCORE:" + str(score))
    canvas.set_font(score_count, 'papyrus', 20)
    canvas.set_color(score_count, 'lawn green')
    live_count = canvas.create_text(width - 100, 60, str(lives))
    canvas.set_font(live_count, 'papyrus', 40)
    canvas.set_color(live_count, 'red3')

    a = "images/strawberry1.png"
    b = "images/watermelon1.png"
    c = "images/orange1.png"
    d = "images/pomegranate1.png"
    e = "images/tomato1.png"
    f = "images/banana1.png"

    while lives > 0:
        x = random.randint(0, width - 50)

        # updates the score
        canvas.set_text(score_count, "CURRENT SCORE: " + str(score))
        canvas.update()

        # creates a random fruit
        if random.random() < 0.05:
            choose = random.randint(0, 5)
            if choose == 0:
                image = a
            elif choose == 1:
                image = b
            elif choose == 2:
                image = c
            elif choose == 3:
                image = d
            elif choose == 4:
                image = e
            elif choose == 5:
                image = f
            fruit = canvas.create_image_with_size(x, 0, 50, 50, image)
            fruits.append(fruit)

        # moves the created fruit to the bottom
        for fruit in fruits:
            mouse_x = canvas.get_mouse_x()
            mouse_y = canvas.get_mouse_y()

            canvas.move(fruit, 0, Y_VELOCITY)

            # takes a live each time a fruit hits the bottom
            if canvas.get_top_y(fruit) > canvas.get_canvas_height() - 50:
                canvas.delete(fruit)
                fruits.remove(fruit)
                lives -= 1
                canvas.set_text(live_count, str(lives))
                #playsound('sounds/Failure.wav', block=False)

            overlapping = canvas.find_overlapping(mouse_x, mouse_y, mouse_x, mouse_y)

            # increases the score by 10 each time the mouse hits a fruit
            for collider in overlapping:
                if collider == fruit:
                    score += 10
                    #playsound('sounds/knife voice.wav', block=False)
                    canvas.delete(collider)
                    canvas.update()
                    fruits.remove(fruit)

        time.sleep(DELAY)

    # shows the final score
    canvas.delete(score_count)
    canvas.delete(live_count)
    canvas.delete(fruits)
    sign = "YOUR FINAL SCORE IS:"

    cw = canvas.get_canvas_width()/2
    ch = canvas.get_canvas_height() / 2
    result = canvas.create_text(cw, ch, sign)
    canvas.set_font(result, 'papyrus', 60)
    result2 = canvas.create_text(cw, ch + 60, str(score))
    canvas.set_font(result2, 'papyrus', 60)





if __name__ == '__main__':
    main()
