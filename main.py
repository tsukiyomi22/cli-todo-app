"""
Todo Application: A CLI-based terminal todo app with persistence.

This script provides a simple and functional command-line interface for managing your todo list.
It uses a JSON file to store data persistently across sessions.
"""

import json
import os
from typing import List, Dict

class TodoApp:
    """
    The main class of the Todo Application.

    Attributes:
        todos (List[Dict]): A list of todo items with their corresponding status.
    """

    def __init__(self):
        self.todos: List[Dict] = []

    def add_todo(self, title: str, description: str) -> None:
        """
        Add a new todo item to the list.

        Args:
            title (str): The title of the todo item.
            description (str): A brief description of the todo item.

        Returns:
            None
        """
        self.todos.append({"title": title, "description": description, "status": "pending"})

    def view_todos(self) -> None:
        """
        Display all todo items in the list.

        Returns:
            None
        """
        if not self.todos:
            print("No todos available.")
            return

        for i, todo in enumerate(self.todos):
            status = "Done" if todo["status"] == "done" else "Pending"
            print(f"{i+1}. {todo['title']} - {status}")

    def mark_done(self, index: int) -> None:
        """
        Mark a todo item as done.

        Args:
            index (int): The index of the todo item to be marked as done.

        Returns:
            None
        """
        if not self.todos or index < 1 or index > len(self.todos):
            print("Invalid todo index.")
            return

        self.todos[index - 1]["status"] = "done"

    def save_data(self) -> None:
        """
        Save the todo data to a JSON file.

        Returns:
            None
        """
        with open("todo.json", "w") as f:
            json.dump(self.todos, f)

    def load_data(self) -> None:
        """
        Load the todo data from a JSON file.

        Returns:
            None
        """
        if not os.path.exists("todo.json"):
            return

        with open("todo.json", "r") as f:
            self.todos = json.load(f)


def main() -> None:
    """
    The main entry point of the script.

    Returns:
        None
    """
    app = TodoApp()

    while True:
        print("\nTodo Application")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Mark Done")
        print("4. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter todo title: ")
            description = input("Enter todo description: ")
            app.add_todo(title, description)
        elif choice == "2":
            app.view_todos()
        elif choice == "3":
            try:
                index = int(input("Enter the todo index to mark as done: "))
                app.mark_done(index)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            break
        else:
            print("Invalid option. Please choose a valid option.")


if __name__ == "__main__":
    main()