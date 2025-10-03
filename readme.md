# Personal Tracker CLI

A simple yet powerful command-line interface (CLI) application for tracking tasks, habits, or any small list. It's built with Python and saves all data locally to a `tracker_data.json` file, ensuring your information persists between sessions.

## Key Features 🚀

- Full CRUD Operations: Create, Read (List), Update, and Delete items.
- Rich Data Storage: Each item tracks its description, status (pending/done), a category, and a timestamp.
- Persistent Storage: Data is automatically saved to `tracker_data.json` after every change.
- Task Filtering: View only "pending" items to focus on what's next.
- Keyword Search: Quickly find any item in your list.
- User-Friendly Interface: A clear, numbered menu and a clean screen for each action.

## How to Run

Make sure you have Python 3 installed.

Save the code as a Python file (e.g., `tracker.py`).

Run it from your terminal:

Bash

```bash
python tracker.py
```

---

## Example: Managing a Project Workflow 📋

This demo shows how the tracker can manage a multi-step project, using the update feature to reflect the evolving status of a task.

### 1. Add the initial project tasks
First, we add the main phases of the project.

```text
Pick: 3
Enter Description: Call Sumit to discuss project requirements
Category (default=general): planning

Pick: 3
Enter Description: Develop main feature for project
Category (default=general): coding
```

### 2. The project plan is set
We view the list. All tasks are [pending].

```text
-- Current items --
1) Call Sumit to discuss project requirements [pending] (planning, 2025-10-03 23:38)
2) Develop main feature for project [pending] (coding, 2025-10-03 23:38)
-------------------
```

### 3. Track progress by updating a task's text and status
As the project moves forward, we update the main development task to reflect its current state.

Update 1: Sumit is checking the work.
```text
Pick: 4
Which one to update? 2
New text (leave blank = keep): Project in progress - Sumit is checking
Mark as (pending/done/skip):
```

Update 2: Sumit found an error, and we're fixing it.
```text
Pick: 4
Which one to update? 2
New text (leave blank = keep): Project in progress - Removing error
Mark as (pending/done/skip):
```

Update 3: The work is finished, so we update the text and mark it as done.
```text
Pick: 4
Which one to update? 2
New text (leave blank = keep): Main feature development finished
Mark as (pending/done/skip): done
```

### 4. Final project overview
The project is complete. A final look at the list shows a clear history of the work done.

```text
-- Current items --
1) Call Sumit to discuss project requirements [done] (planning, 2025-10-03 23:40)
2) Main feature development finished [done] (coding, 2025-10-03 23:42)
-------------------
```

---

## Design Choices 💡
Data Format (JSON): I chose JSON over a simple line-by-line .txt file because it allows for structured data. This makes it easy to store multiple pieces of information for each task (like status, category, and timestamp) and extend the program with new features in the future.

Code Structure: The code is separated into helper functions (like clear_screen, _get_index), core functions (like add_item, update_item), and a main loop. This separation of concerns makes the code cleaner, easier to read, and simpler to debug or modify.

## AI Disclosure 🤖
In the spirit of honesty and transparency required by the contest, I utilized multiple AI assistants to help refine this project. Here is a breakdown of how they were used:

ChatGPT: I used ChatGPT for code review to get feedback on my Python code's structure, clarity, and adherence to good practices.

Google Gemini: I used Google Gemini for documentation, specifically to help generate the content and structure for this README file, including the detailed usage example.