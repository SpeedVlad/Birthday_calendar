# 🎂 Birthday Calendar - Event Management App

A fun and interactive **Desktop Application** built with **Python** that helps you manage birthdays and important dates. This project uses a graphical calendar interface to add, remove, and track special events throughout the year.

---

## 📋 About This Project

Birthday Calendar is a Python desktop application that demonstrates:
- **GUI Programming** - Building user interfaces with Tkinter
- **Data Management** - Storing and retrieving event information
- **Event Handling** - Responding to user interactions
- **File Operations** - Loading images dynamically
- **Calendar Integration** - Using advanced calendar widgets

Perfect for managing birthdays, anniversaries, and other important dates you don't want to forget!

---

## ✨ Key Features

### 📅 **Interactive Calendar**
- Visual calendar display with large, easy-to-read dates
- Click on any date to select it
- Calendar events highlighted with colored tags
- Font size optimized for readability

### 🎉 **Event Management**
- **Add Events** - Create new birthday/event entries for any date
- **Remove Events** - Delete events with confirmation dialog
- **Show Events** - Display event details with a fun animated GIF reminder
- **Color Coding** - Change event highlight colors (Green, Blue, Yellow)

### 💾 **Data Persistence**
- Events stored in memory during session
- Easy to extend with file saving (JSON/database)
- Dictionary-based storage for fast lookups

### 🎨 **User Interface**
- Clean, intuitive button layout
- Color-coded action buttons
- Confirmation dialogs for important actions
- Error handling with helpful messages
- Fun GIF display when showing events

### ✅ **Interactive Reminders**
- "Did you congratulate?" prompt when viewing events
- Encouragement messages to follow up
- Visual feedback with funny cat GIF

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python 3** | Core programming language |
| **Tkinter** | GUI framework (built into Python) |
| **tkcalendar** | Advanced calendar widget |
| **PhotoImage** | Image handling and animation |

---

## 📂 Project Structure

```
Birthday_calendar/
├── main.py              # Main application code
├── funny-cat.gif        # Fun reminder image
└── README.md            # This file
```

---

## 🚀 How to Use

### Installation

1. **Install Python 3** (if not already installed)
   - Download from [python.org](https://www.python.org/)

2. **Install Required Libraries**
   ```bash
   pip install tkcalendar
   ```

3. **Clone the Repository**
   ```bash
   git clone https://github.com/SpeedVlad/Birthday_calendar.git
   cd Birthday_calendar
   ```

### Running the Application

```bash
python main.py
```

The calendar window will open, and you're ready to start tracking birthdays!

---

## 📖 How to Use the App

### Step-by-Step Guide

1. **Select a Date**
   - Click on any date in the calendar to select it
   - The selected date appears highlighted

2. **Add an Event**
   - Type the event description in the text field (e.g., "Mom's Birthday")
   - Click **"Add event"** button
   - The event now appears on that date with a colored tag

3. **View an Event**
   - Select the date with the event
   - Click **"Show event"** button
   - A funny cat GIF appears with the event reminder
   - Answer the prompt: "Did you congratulate?"
   - Get feedback based on your response

4. **Remove an Event**
   - Select the date with the event to delete
   - Click **"Remove event"** button
   - Confirm the deletion in the dialog
   - The event disappears from the calendar

5. **Change Event Colors**
   - Click **"Green"**, **"Blue"**, or **"Yellow"** buttons
   - Confirm your choice in the dialog
   - All event tags change to the new color
   - Helps you organize different types of events

---

## 💡 Learning Outcomes

This project demonstrates:

✅ **GUI Programming**
- Creating windows and buttons
- Text input fields
- Dialog boxes for user feedback
- Image display in windows
- Layout management with `.place()`

✅ **Python Programming**
- Functions and function calls
- Dictionaries for data storage
- String manipulation
- Exception handling (try/except)
- Global variables

✅ **Event-Driven Programming**
- Button click handlers
- Responding to user actions
- Dialog confirmations
- Error handling

✅ **Data Management**
- Storing events in dictionaries
- Searching and retrieving data
- Updating and deleting entries
- Data validation

---

## 🎯 Code Breakdown

### Key Functions

**`add_event()`** - Adds a new event to the calendar
```python
- Gets selected date from calendar
- Gets description from text entry
- Stores in events dictionary
- Updates calendar display
- Clears the input field
```

**`remove_event()`** - Removes an event with confirmation
```python
- Gets selected date
- Asks for confirmation
- Removes from dictionary
- Updates display
- Shows warning if event doesn't exist
```

**`show_event()`** - Displays event with fun reminder
```python
- Retrieves event description
- Displays funny-cat.gif
- Shows "Did you congratulate?" prompt
- Provides encouraging messages
```

**`update_calendar()`** - Refreshes calendar display
```python
- Loops through all events
- Creates calendar tags for each
- Applies color formatting
- Updates visual display
```

---

## 🔧 How to Customize

### 1. **Change the Reminder Image**
```python
filename = "your-image.png"  # Replace with your image
```

### 2. **Modify Button Colors**
```python
add = Button(..., bg="Orange")  # Change to any color
```

### 3. **Adjust Window Size**
```python
screen.geometry("1100x550")  # Change width and height
```

### 4. **Add More Colors**
```python
def color_purple_event():
    global color
    if mb.askyesno("Color", "Choose Purple?"):
        color = "Purple"
        cal.tag_config("reminder", background=color)
```

### 5. **Save Events to File**
```python
import json

def save_events():
    with open('events.json', 'w') as f:
        json.dump(events, f)
```

---

## 🎓 Perfect For Sixth Form Application

This project shows admissions staff:
- **Problem-Solving** - Creating a useful application
- **GUI Programming** - Understanding user interfaces
- **Python Skills** - Writing clean, functional code
- **User Experience** - Making software easy to use
- **Debugging** - Handling errors gracefully

---

## 🐛 Troubleshooting

### "No module named 'tkcalendar'"
```bash
pip install tkcalendar
```

### "Image file not found" Error
- Make sure `funny-cat.gif` is in the same folder as `main.py`
- Check the filename spelling matches exactly

### Buttons not responding
- Close and reopen the application
- Check that Python installation is complete

---

**Created by:** SpeedVlad  
**Type:** Desktop Application / Learning Project  
**Difficulty:** Beginner to Intermediate  
**Technologies:** Python, Tkinter, tkcalendar
