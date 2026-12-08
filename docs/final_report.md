# Productivity Tracker – Final Project Report

## 1. Introduction

Productivity Tracker is a Python-based desktop application developed to help users organize tasks and monitor their productivity. It provides a graphical interface for managing tasks and analyzing task completion.

## 2. Objectives

- Develop a task management application.
- Implement task creation, updating and deletion.
- Store task information using CSV file handling.
- Analyze productivity using Pandas.
- Generate charts using Matplotlib.
- Implement input validation and exception handling.
- Perform automated testing using Pytest.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| Pandas | Productivity data analysis |
| Matplotlib | Data visualization |
| CSV | Task data storage |
| Pytest | Automated testing |

## 4. System Design

The project follows a modular structure.

- `main.py`: Application entry point.
- `gui/dashboard.py`: Desktop dashboard and user interactions.
- `modules/task_manager.py`: Task management operations.
- `modules/storage.py`: CSV file handling.
- `modules/analytics.py`: Productivity analysis and chart generation.
- `modules/validators.py`: Input validation.
- `tests/test_task_manager.py`: Automated test cases.

## 5. Application Features

The application provides the following features:

1. Add new tasks.
2. View saved tasks.
3. Update task details.
4. Delete tasks.
5. Mark tasks as completed.
6. Display total, completed, pending and in-progress tasks.
7. Generate productivity charts.
8. Validate task details before saving.

## 6. Data Storage

Task records are stored in `data/tasks.csv`.

Each task contains:

- Task ID
- Task Name
- Category
- Priority
- Deadline
- Status
- Creation Date

CSV file handling is implemented using Python's built-in CSV module.

## 7. Productivity Analysis

Pandas is used to calculate:

- Total number of tasks.
- Completed tasks.
- Pending tasks.
- In-progress tasks.
- Task completion percentage.
- Category-wise task distribution.
- Priority-wise task distribution.

Matplotlib generates three charts:

- Task Status Distribution.
- Category-wise Task Distribution.
- Priority-wise Task Distribution.

## 8. Testing and Exception Handling

Pytest is used to test the task management functionality.

The automated test suite contains 14 test cases covering:

- Adding tasks.
- Viewing tasks.
- Searching for tasks.
- Updating tasks.
- Deleting tasks.
- Marking tasks as completed.
- Invalid task names.
- Invalid categories.
- Invalid priorities.
- Invalid deadlines.
- Invalid statuses.
- Operations involving nonexistent tasks.

All 14 automated tests passed during testing using:

`python -m pytest -v`

Input validation is implemented to prevent invalid task information from being saved.

## 9. Results

The project successfully implements a desktop-based productivity management system.

The application provides an interactive dashboard, CSV-based data storage, task management functionality and productivity visualization.

The GUI features were manually tested, including task creation, updating, deletion, completion and analytics.

## 10. Future Scope

Possible improvements include:

- Task reminders and notifications.
- Calendar integration.
- User authentication.
- Advanced productivity reports.
- Exporting reports to PDF.
- Improved dashboard visualizations.

## 11. Conclusion

The Productivity Tracker project demonstrates the practical application of Python programming, modular development, file handling, data analysis, visualization, graphical user interfaces and software testing.

The project successfully combines these concepts into a functional desktop application.