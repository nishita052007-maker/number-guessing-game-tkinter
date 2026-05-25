# Number Guessing Game 1.0 (Tkinter GUI Implementation)
# An implementation of the Binary Search Algorithm within an event-driven framework
import tkinter as tk
main = tk.Tk() # creates main window
main.title("Number Guessing Game 1.0") # names the main window
main.geometry('350x200')


range_of = [i for i in range(1,101)]
left = 0
right = 99
mid = (left+right)//2
guess = range_of[mid]
ins = tk.Label(main, text="Welcome to The Number Guessing Game\n Just think of a number between 1 to 100, and \nthe computer shall guess it for you!")
ins.pack()
answer_comp = tk.Label(main, text = f"Is your number {range_of[mid]} ?") #creating a label
answer_comp.pack()

def read_fb1():
    #this fn works if the current guess is too Low
    global left, right, mid
    left = mid + 1
    mid = (left + right)//2
    calculate()
    
    
inp_but1 = tk.Button(main, text = "Too Low !", command = read_fb1)
inp_but1.pack()

def read_fb2():
    # Inside a GUI, we must shift boundaries FIRST based on the user's hint, 
    # then calculate the next midpoint, since execution relies on event clicks instead of a loop.
    
    #this fn works if the current guess is too high
    global left, right, mid
    right = mid - 1
    mid = (left + right)//2
    calculate()
    
inp_but2 = tk.Button(main, text = "Too High !", command = read_fb2)
inp_but2.pack()

def read_fb3():
    #this fn ends the loop and prog if comp found the correct ans
    answer_comp.config(text = f"Awesome ! Your number was indeed {guess} !")
    inp_but1.destroy()
    inp_but2.destroy()
    inp_but3.destroy()
    ins.destroy()
inp_but3 = tk.Button(main, text = "Yes, that's right !", command = read_fb3)
inp_but3.pack()

def calculate():
    global guess
    guess = range_of[mid]
    answer_comp.config(text=f"So, is your number {guess} ?")

main.mainloop()
