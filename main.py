import math
from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
main_timer = NONE
mark = NONE
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global mark
    window.after_cancel(main_timer)
    canvas.itemconfig(timer_text,text="00:00")
    label.config(text="Timer")
    mark = ""
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global tick_mark
    global reps
    reps += 1
    work_sec = WORK_MIN*60
    short_break_sec = SHORT_BREAK_MIN*60
    long_break_sec = LONG_BREAK_MIN*60
    count_down(work_sec)
    if reps % 8 == 0:
        count_down(long_break_sec)
        label.config(text="Break",fg=RED)
    elif reps %2 == 0:
        count_down(short_break_sec)
        label.config(text="Break",fg=PINK)

    else:
        count_down(work_sec)
        label.config(text="Work",fg=GREEN)








# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):



    minutes = int(count/60)
    remaining_sec = count%60

    if remaining_sec == 0:
        remaining_sec = "00"

    sec = [1,2,3,4,5,6,7,8,9]
    for i in sec:
        if i == remaining_sec:
            remaining_sec = f"0{i}"



    global mark
    if count>=0:
        global main_timer
        canvas.itemconfig(timer_text,text=f"{minutes}:{remaining_sec}")
        main_timer = window.after(1000,count_down, count-1)
    else:
        start_timer()
        mark = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            mark+= "✅"
        check_marks.config(text=mark)






# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50)
window.config(bg=YELLOW)



#setting up the image in the window


canvas = Canvas(width=200,height=230)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(101,115,image=tomato_img)
canvas.config(bg=YELLOW,highlightthickness=0)
timer_text = canvas.create_text(103,135,text="00:00",fill="white",font=(FONT_NAME,23,"bold"))
canvas.grid(row=1,column=1)


#adding text and buttons


label = Label(text="Timer",font=(FONT_NAME,36,"bold"))
label.config(fg=GREEN,bg=YELLOW,padx=20)
label.grid(row=0,column=1)


button_start = Button(text="Start",fg="black",highlightthickness=0)
button_start.config(bg="white",highlightthickness=0)
button_start.config(command=start_timer)
button_start.grid(row=2,column=0)


button_reset = Button(text="Reset",fg="black",bg="white",command=reset_timer)

button_reset.grid(row=2,column=2)


tick_mark = "✅"
check_marks = Label(text=tick_mark)
check_marks.config(fg = GREEN,bg = YELLOW)
check_marks.grid(row=2,column=1)



window.mainloop()