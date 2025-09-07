from tkinter import Tk, Button, Entry, PhotoImage, Label, messagebox as mb
from tkcalendar import Calendar

screen = Tk()
screen.geometry("1100x550")
screen.title("Birthday calendar")

# Times, Helvetica, Courier, Arial
events = dict()
cal = Calendar(screen, font="Arial 20")
color = "Green"


def color_green_event():
    global color
    if mb.askyesno("Color", "You are seriously"):
      color = "green"
      cal.tag_config("reminder", background=color)

def color_red_event():
    global color
    if mb.askyesno("Color", "You are seriously"):
      color = "Blue"
      cal.tag_config("reminder", background=color)

def color_yellow_event():
    global color
    if mb.askyesno("Color", "You are seriously"):
      color = "Yellow"
      cal.tag_config("reminder", background=color)

def add_event():
    date = cal.selection_get()
    description = entry.get()

    if len(description) != 0:
        events[date] = description
        entry.delete(0, 'end')
        update_calendar()
    else:
        mb.showerror("Empty entry", "Enter the event")


def remove_event():
    date = cal.selection_get()
    if mb.askyesno("Remove event", "You are seriously"):
        try:
            events.pop(date)
            cal.calevent_remove()
            update_calendar()
        except:
            mb.showwarning("Warning", "Event not exist")


def update_calendar():
    for key in events.keys():
        for value in events.get(key):
            cal.calevent_create(key, value, "reminder")
            cal.tag_config("reminder", background=color)


def show_event():
    date = cal.selection_get()
    for value in events.values():
     if events.get(date) == value:
        val = events.get(date)
        filename = "funny-cat.gif"
        try:
           image = PhotoImage(file=filename)
           resize = image.subsample(2, 2)
           img_label = Label(image=resize)
           img_label.place(x = 300, y = 200)
           ask = mb.askyesno("Did you congratulate?", val)
           if ask:
             mb.showinfo("Good", "Nice")
           else:
             mb.showwarning("Bad", "Go to congratulate!!!")
        except:
            mb.showerror("File not found", "Image is not found")




label = Label(screen, text="Write event", font=25)
entry = Entry(screen, width=20, font=25)
add = Button(screen, text="Add event", width=20, font=25, command=add_event, bg = "Orange")
remove = Button(screen, text="Remove event", width=20, font=25, command=remove_event, bg = "Orange")
show = Button(screen, text="Show event", width=20, font=25, command = show_event, bg = "Orange")
label_1 = Label(screen, text="Color date calendar:", font=200)
Color_Green = Button(screen, text="Green", width=20, font=25, command = color_green_event, bg = "green")
Color_Red = Button(screen, text="Red", width=20, font=25, command = color_red_event, bg = "Red")
Color_Yellow = Button(screen, text="Yellow", width=20, font=25, command = color_yellow_event, bg = "Yellow")

label.place(x=50, y=50)
entry.place(x=50, y=100)
add.place(x=50, y=150)
remove.place(x=50, y=200)
show.place(x=50, y=250)
cal.place(x=500, y=50)
label_1.place(x=50, y=300)
Color_Green.place(x=50, y=350)
Color_Red.place(x=50, y=400)
Color_Yellow.place(x=50, y=450)

screen.mainloop()