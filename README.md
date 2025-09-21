# TaDone - Todo List Application

A beautiful and functional todo list application available in both web and command-line versions, featuring modern design, comprehensive error handling, and persistent storage.

## 🌟 Features

### Core Functionality
- ✅ **Add new tasks** with input validation
- 📋 **List all tasks** with completion status  
- ✓ **Mark tasks as completed** with visual feedback
- 🗑️ **Delete individual tasks** with confirmation
- 🧹 **Clear all completed tasks** in bulk
- 💾 **Persistent storage** (localStorage for web, JSON for CLI)

### User Experience  
- 🎨 **Beautiful modern UI** with custom Tadone branding
- 📱 **Responsive design** that works on all devices
- ⌨️ **Keyboard shortcuts** (Enter to add tasks)
- 🛡️ **Comprehensive error handling** with user-friendly messages
- ✨ **Smooth animations** and hover effects
- � **Custom color palette** with nature-inspired colors

## 🚀 Live Demo

**Web Version:** Open `todo-web.html` in your browser or deploy to Netlify
**CLI Version:** Run the Python script in your terminal

## 💻 Usage

### Web Version (Recommended)
Simply open `todo-web.html` in any modern web browser. No installation required!

### CLI Version  
```bash
python todo-list.py
```

### Menu Options

1. **Add task** - Add a new task to your to-do list
2. **List tasks** - Display all tasks with their completion status
3. **Complete task** - Mark a task as completed
4. **Delete task** - Remove a task from the list
5. **Clear completed tasks** - Remove all completed tasks at once
6. **Quit** - Exit the application

## Error Handling

The application includes comprehensive error handling for:

- Empty or whitespace-only task descriptions
- Invalid task IDs (non-numeric or non-existent)
- File I/O errors when saving/loading data
- JSON parsing errors
- User interruption (Ctrl+C)

## Data Storage

Tasks are automatically saved to a `todos.json` file in the same directory. The file includes:
- Unique task IDs
- Task descriptions
- Completion status
- Creation timestamps

## Example Usage

```
🚀 Todo List Manager
1. Add task
2. List tasks
3. Complete task
4. Delete task
5. Clear completed tasks
6. Quit
------------------------------
Choose an option (1-6): 1
Enter task description: Buy groceries
✓ Added: 'Buy groceries'

Choose an option (1-6): 2

📋 Your To-Do List:
--------------------------------------------------
1. ○ Buy groceries
--------------------------------------------------
Completed: 0/1 tasks
```

## 🛠️ Technology Stack

### Web Version
- **Frontend**: Pure HTML5, CSS3, and Vanilla JavaScript
- **Storage**: Browser localStorage API
- **Design**: Custom CSS with modern gradients and animations
- **No frameworks required** - runs in any modern browser

### CLI Version  
- **Language**: Python 3.6+
- **Storage**: JSON file system
- **Dependencies**: None (uses only Python standard library)

## 🎨 Design System

### Color Palette
- **Black Olive** (#32322C) - Primary text and accents
- **Jade** (#0E816A) - Success states and primary actions  
- **Mint** (#13C4A3) - Interactive elements and highlights
- **Aquamarine** (#79F6DD) - Backgrounds and soft accents
- **Saffron** (#F7C548) - Warning states and hover effects
- **Goldenrod** (#DB8606) - Secondary actions and borders

## 🚀 Deployment

### Deploy to Netlify
1. Create a new repository on GitHub
2. Upload all files (ensure `assets/` folder is included)
3. Connect your GitHub repository to Netlify
4. Deploy from the root directory
5. Your app will be live at `https://your-app-name.netlify.app`

### Local Development
```bash
# For web version - just open in browser
open todo-web.html

# For CLI version
python todo-list.py
```

## 📁 Project Structure
```
├── todo-web.html          # Web application (main file)
├── todo-list.py           # CLI Python application  
├── assets/                # Images and branding assets
│   ├── favicon-tadone.svg
│   ├── tadone-background.png
│   └── tadone-logo-dark.png
└── README.md             # Documentation
```

## 🎯 Requirements

### Web Version
- Modern web browser (Chrome, Firefox, Safari, Edge)
- No installation required

### CLI Version  
- Python 3.6 or higher
- No external dependencies
