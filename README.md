
Task Tracker CLI

Overview:
This is a simple command-line to-do list app written in Python. It lets you add tasks (with a title and optional description), list all tasks, mark them as completed, and delete them. All tasks are saved in `tasks.json` so you don't lose your work.

Features:
- Add a task (title + optional description)
- List all tasks (ID, title, description, status)
- Mark task as completed
- Delete task
- Data persistence in `tasks.json`

Setup:
1. Create a Python virtual environment:
   ```sh
   python3 -m venv source/venv
   source source/venv/bin/activate
   ```
2. (Optional) Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

Usage:
To run the CLI, just use:
```sh
python main.py
```

File Structure:
- main.py: CLI entry point
- task_manager.py: Task management functions
- storage.py: JSON read/write functions
- tasks.json: Task data
- README.md: Instructions and notes

Personal Notes & Challenges:
- I tried to keep the code modular and readable, splitting logic into separate files.
- Error handling was a bit tricky, especially for user input and file operations. I added checks for empty titles and invalid IDs.
- I avoided using any external libraries to keep things simple and portable.
- The hardest part was making sure the CLI feels natural and user-friendly, with clear prompts and messages.
- If I had more time, I'd add due dates and sorting, but the current version covers all the basics.

Extra:
- No external dependencies required for basic functionality.
- For bonus features, you can extend the data model and logic as needed.
