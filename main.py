from tkinter import *
import random

GAME_WIDTH = 600
GAME_HEIGHT = 300
SPEED = 200
SPACE_SIZE = 20
BODY_PARTS = 3
SNAKE_COLOR = "blue"
FOOD_COLOR = "yellow"
BACKGROUND_COLOR = "black"

class Snake:
	
	def __init__(self):
		
		self.body_size = BODY_PARTS
		self.coordinates = []
		self.squares = []
		
		for i in range(0 , BODY_PARTS):
			self.coordinates.append([0 , 0])
			
		for x , y in self.coordinates:
			square = canvas.create_rectangle(x ,y , x+SPACE_SIZE , y+SPACE_SIZE , fill=SNAKE_COLOR , tag="snake")
			self.squares.append(square)
		
	
class Food:
	
	def __init__(self):
		
		x = random.randint(0 , int((GAME_WIDTH/SPACE_SIZE) - 1)) * SPACE_SIZE
		y = random.randint(0 , int((GAME_HEIGHT/SPACE_SIZE) - 1)) * SPACE_SIZE
		
		self.coordinates = [x , y]
		
		canvas.create_oval(x , y , x+SPACE_SIZE , y+SPACE_SIZE , fill=FOOD_COLOR , tag="food")
	
def next_turn(snake , food):
	
	x,y = snake.coordinates[0]
	
	if direction == "up":
		y -= SPACE_SIZE
		
	elif direction == "down":
		y += SPACE_SIZE
		
	elif direction == "left":
		x -= SPACE_SIZE
		
	elif direction == "right":
		x += SPACE_SIZE
	
	snake.coordinates.insert(0 , (x , y))
	
	square = canvas.create_rectangle(x , y , x+SPACE_SIZE , y+SPACE_SIZE , fill=SNAKE_COLOR )	
	snake.squares.insert(0 , square)

	if x == food.coordinates[0] and y == food.coordinates[1]:
		
		global score 
		score += 10
		score_label.config(text=f"Score:{score}")
		
		canvas.delete("food")
		food = Food()
	
	else:	#to delete last box of snake	
		del snake.coordinates[-1]
		canvas.delete(snake.squares[-1])
		del snake.squares[-1]
		
	if check_collisions(snake):
		game_over()
	
	else:
		window.after(SPEED , next_turn , snake , food)
		

def change_direction(new_direction):
	
	global direction
	
	if new_direction == "left":
		if direction != "right":
			direction = new_direction
	
	elif new_direction == "right":
		if direction != "left":
			direction = new_direction
			
	elif new_direction == "up":
		if direction != "down":
			direction = new_direction	

	elif new_direction == "down":
		if direction != "up":
			direction = new_direction

def check_collisions(snake):
	
	x,y = snake.coordinates[0]
	
	if x < 0 or x >= GAME_WIDTH:
		return True
		
	elif y < 0 or y >= GAME_HEIGHT:
		return True
		
	for body_part in snake.coordinates[1:]:
		if x == body_part[0] and y == body_part[1]:
			return True
			
	return False
	
	
def game_over():
	canvas.delete(ALL)
	canvas.create_text(canvas.winfo_width()/2,canvas.winfo_height()/2,font=("Arial",30),text="Game Over :(",fill="red",tag="gameover")
	
def restart():
	global canvas
	global frame
	global Restart
	global quit
	
	canvas.destroy()
	frame.destroy()
	Restart.destroy()
	quit.destroy()
	
		
	canvas = Canvas(window ,          
                    bg=BACKGROUND_COLOR ,       
                    height=GAME_HEIGHT , 
                    width=GAME_WIDTH)
	canvas.pack(side=TOP)
	global score 
	score = 0
	score_label.config(text=f"Score:{score}")
	global direction 
	direction = "down"
	
	frame = Frame(window,bg="brown")
	frame.pack()

	right_Button = Button(frame , text="R",
	font=("Bold", 20), command= lambda:change_direction("right"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

	left_Button = Button(frame , text="L", 	font=("Bold", 20), command= lambda:change_direction("left"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

	up_Button = Button(frame , text="U", 	font=("Bold", 20), command= lambda:change_direction("up"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

	down_Button = Button(frame , text="D", font=("Bold", 20), command= lambda:change_direction("down"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

	Restart = Button(window, text="Restart", 	font=("consolas",15), width=15,height=2,command=restart,relief=GROOVE, bd=10,bg="#4681f4")
	Restart.pack(pady=5)

	quit = Button(window, text="Quit", command=Quit, bg="#4681f4", bd=4,relief=GROOVE, width=15)
	quit.pack()
	
	snake = Snake()
	food = Food()
	next_turn(snake,food)

def Quit():
	window.destroy()

window = Tk()
window.config(bg="brown")
window.geometry("600x600")
tilte = Label(window , text="Snake Game",font=("Arial",20,'underline'),bg="blue",fg="yellow",relief=RAISED, bd=8).pack()

#space_Label = Label(window, text="", height=1,bg="brown").pack()

score = 0
direction = 'down'

score_label = Label(window , text=f"Score: {score}", font=("consolas",20),bg="black",fg="lime")
score_label.pack(pady=5)

canvas = Canvas(window ,          
                    bg=BACKGROUND_COLOR ,       
                    height=GAME_HEIGHT , 
                    width=GAME_WIDTH,
                    )



canvas.pack()

frame = Frame(window,bg="brown")
frame.pack()

right_Button = Button(frame , text="R", font=("Bold", 20), command= lambda: change_direction("right"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

left_Button = Button(frame , text="L", font=("Bold", 20), command= lambda: change_direction("left"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

up_Button = Button(frame , text="U", font=("Bold", 20), command= lambda: change_direction("up"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

down_Button = Button(frame , text="D", font=("Bold", 20), command= lambda: change_direction("down"),relief=GROOVE, bd=10,bg="#196604",fg="yellow")

Restart = Button(window, text="Restart", font=("consolas",15), width=15,height=2,command=restart,relief=GROOVE, bd=10,bg="#4681f4")
Restart.pack(pady = 5)

quit = Button(window, text="Quit", command=Quit, bg="#4681f4", bd=4,relief=GROOVE, width=15)
quit.pack()

window.bind("<Up>", lambda event: change_direction("up"))
window.bind("<Down>", lambda event: change_direction("down"))
window.bind("<Left>", lambda event: change_direction("left"))
window.bind("<Right>", lambda event: change_direction("right"))


window.update()

snake = Snake()
food = Food()

next_turn(snake , food)

window.mainloop()