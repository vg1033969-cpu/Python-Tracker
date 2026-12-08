# Productivity Tracker – Project Planning

## 1. Project Overview

Productivity Tracker is a Python-based task and productivity management system designed to help users organize daily tasks, track their progress, and analyze productivity trends.

The application will provide task management features, permanent data storage, productivity analysis, and visual reports.

## 2. Project Objectives

- Create and manage daily tasks.
- Organize tasks according to categories.
- Assign priorities to tasks.
- Track task completion status.
- Store task records using CSV files.
- Analyze productivity using Pandas.
- Generate charts using Matplotlib.
- Handle invalid inputs and unexpected errors.

## 3. Task Fields

Each task will contain the following information:

| Field | Description |
|---|---|
| Task ID | Unique identification number |
| Task Name | Name of the task |
| Category | Study, Personal, Work or Other |
| Priority | High, Medium or Low |
| Deadline | Task completion deadline |
| Status | Pending, In Progress or Completed |
| Created Date | Date when the task was created |

## 4. Task Categories

The application will support four categories:

1. Study
2. Personal
3. Work
4. Other

## 5. Priority Rules

- High: Tasks requiring immediate attention.
- Medium: Tasks with normal importance.
- Low: Tasks with less urgency.

## 6. Task Status

- Pending: Task has not been started.
- In Progress: Task is currently being performed.
- Completed: Task has been successfully finished.

## 7. Storage Method

The application will use CSV (Comma-Separated Values) files for permanent data storage.

The main data file will be:

`data/tasks.csv`

Task records will be loaded when the application starts and saved whenever changes are made.

## 8. Main Functionalities

The application will provide:

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Mark Task as Completed
7. View Productivity Summary
8. Generate Productivity Charts
9. Exit Application

## 9. Productivity Analysis

Using Pandas, the application will calculate:

- Total number of tasks.
- Number of completed tasks.
- Number of pending tasks.
- Number of tasks in progress.
- Overall completion percentage.
- Category-wise task distribution.
- Priority-wise task distribution.

## 10. Visualization

Matplotlib will be used to generate:

- Pie chart showing task status distribution.
- Bar chart showing category-wise tasks.
- Bar chart showing task priority distribution.

Charts will be stored in:

`reports/charts/`

## 11. Input Validation and Exception Handling

The application will validate:

- Empty task names.
- Invalid task IDs.
- Invalid categories.
- Invalid priorities.
- Invalid dates.
- Incorrect menu choices.
- Missing or corrupted CSV files.

Appropriate exception handling will be implemented to prevent unexpected application crashes.

## 12. Expected Output

The final application will provide a working productivity management system with task storage, task management operations, productivity summaries, visual charts, and error handling.

## 13. Technologies Used

- Python
- Pandas
- Matplotlib
- CSV
- Pytest
- Visual Studio Code
- Ubuntu (WSL)