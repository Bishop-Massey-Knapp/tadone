#!/usr/bin/env python3
"""
A minimal To-Do list CLI application with functions, error handling, and input validation.
"""

import sys
import json
import os
from datetime import datetime


class TodoList:
    """A simple To-Do list manager."""
    
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = self.load_todos()
    
    def load_todos(self):
        """Load todos from JSON file with error handling."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as file:
                    return json.load(file)
            return []
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading todos: {e}")
            print("Starting with empty todo list.")
            return []
    
    def save_todos(self):
        """Save todos to JSON file with error handling."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.todos, file, indent=2)
        except IOError as e:
            print(f"Error saving todos: {e}")
    
    def add_todo(self, task):
        """Add a new todo item with input validation."""
        if not task or not task.strip():
            raise ValueError("Task cannot be empty")
        
        todo_item = {
            "id": len(self.todos) + 1,
            "task": task.strip(),
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        self.todos.append(todo_item)
        self.save_todos()
        print(f"✓ Added: '{task.strip()}'")
    
    def list_todos(self):
        """Display all todos."""
        if not self.todos:
            print("No todos found. Add some tasks to get started!")
            return
        
        print("\n📋 Your To-Do List:")
        print("-" * 50)
        
        for todo in self.todos:
            status = "✓" if todo["completed"] else "○"
            print(f"{todo['id']}. {status} {todo['task']}")
        
        print("-" * 50)
        completed = sum(1 for todo in self.todos if todo["completed"])
        total = len(self.todos)
        print(f"Completed: {completed}/{total} tasks")
    
    def complete_todo(self, task_id):
        """Mark a todo as completed with input validation."""
        try:
            task_id = int(task_id)
        except ValueError:
            raise ValueError("Task ID must be a number")
        
        todo = self.find_todo_by_id(task_id)
        if todo is None:
            raise ValueError(f"Task with ID {task_id} not found")
        
        if todo["completed"]:
            print(f"Task '{todo['task']}' is already completed!")
        else:
            todo["completed"] = True
            self.save_todos()
            print(f"✓ Completed: '{todo['task']}'")
    
    def delete_todo(self, task_id):
        """Delete a todo with input validation."""
        try:
            task_id = int(task_id)
        except ValueError:
            raise ValueError("Task ID must be a number")
        
        todo = self.find_todo_by_id(task_id)
        if todo is None:
            raise ValueError(f"Task with ID {task_id} not found")
        
        task_name = todo["task"]
        self.todos.remove(todo)
        # Reassign IDs to maintain sequence
        for i, todo in enumerate(self.todos):
            todo["id"] = i + 1
        self.save_todos()
        print(f"🗑️  Deleted: '{task_name}'")
    
    def find_todo_by_id(self, task_id):
        """Find a todo by its ID."""
        for todo in self.todos:
            if todo["id"] == task_id:
                return todo
        return None
    
    def clear_completed(self):
        """Remove all completed todos."""
        completed_count = sum(1 for todo in self.todos if todo["completed"])
        if completed_count == 0:
            print("No completed tasks to clear.")
            return
        
        self.todos = [todo for todo in self.todos if not todo["completed"]]
        # Reassign IDs to maintain sequence
        for i, todo in enumerate(self.todos):
            todo["id"] = i + 1
        self.save_todos()
        print(f"🧹 Cleared {completed_count} completed task(s)")


def get_user_input(prompt):
    """Get user input with validation."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n👋 Goodbye!")
        sys.exit(0)


def show_menu():
    """Display the main menu."""
    print("\n🚀 Todo List Manager")
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Clear completed tasks")
    print("6. Quit")
    print("-" * 30)


def main():
    """Main application loop."""
    todo_list = TodoList()
    
    print("Welcome to your To-Do List Manager! 📝")
    
    while True:
        try:
            show_menu()
            choice = get_user_input("Choose an option (1-6): ")
            
            if choice == "1":
                task = get_user_input("Enter task description: ")
                todo_list.add_todo(task)
            
            elif choice == "2":
                todo_list.list_todos()
            
            elif choice == "3":
                todo_list.list_todos()
                if todo_list.todos:  # Only ask for ID if there are todos
                    task_id = get_user_input("Enter task ID to complete: ")
                    todo_list.complete_todo(task_id)
            
            elif choice == "4":
                todo_list.list_todos()
                if todo_list.todos:  # Only ask for ID if there are todos
                    task_id = get_user_input("Enter task ID to delete: ")
                    todo_list.delete_todo(task_id)
            
            elif choice == "5":
                todo_list.clear_completed()
            
            elif choice == "6":
                print("👋 Goodbye! Your todos are saved.")
                break
            
            else:
                print("❌ Invalid choice. Please select 1-6.")
        
        except ValueError as e:
            print(f"❌ Error: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()