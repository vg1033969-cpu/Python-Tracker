# Productivity Tracker

A Python-based desktop application designed to help users manage daily tasks and monitor their productivity.

## Features

- Add new tasks with categories, priorities and deadlines.
- View all tasks in a dashboard.
- Update existing tasks.
- Delete tasks.
- Mark tasks as completed.
- Store task information in a CSV file.
- View productivity statistics.
- Generate productivity charts using Matplotlib.
- Validate user input and handle exceptions.

## Technologies Used

- Python
- Tkinter
- Pandas
- Matplotlib
- CSV
- Pytest

## Project Structure

```text
ProductivityTracker/
├── main.py
├── gui/
│   ├── __init__.py
│   └── dashboard.py
├── modules/
│   ├── __init__.py
│   ├── task_manager.py
│   ├── storage.py
│   ├── analytics.py
│   └── validators.py
├── data/
│   └── tasks.csv
├── reports/
│   └── charts/
├── tests/
│   └── test_task_manager.py
├── screenshots/
├── docs/
│   ├── project_plan.md
│   ├── test_cases.md
│   └── final_report.md
├── requirements.txt
└── README.md
```

## Installation

Clone or download the project.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Make sure Tkinter is installed for your Python version.

## Running the Application

Activate the virtual environment:

```bash
source venv/bin/activate
```

Run:

```bash
python main.py
```

## Running Tests

Execute the automated tests:

```bash
python -m pytest -v
```

## Data Storage

Task information is stored locally in `data/tasks.csv`.

## Productivity Reports

The application generates the following charts:

- Task Status Distribution
- Category-wise Task Distribution
- Priority-wise Task Distribution

Charts are saved in `reports/charts/`.

## Project Objective

The objective of this project is to develop a simple productivity management system using Python, file handling, data analysis, visualization and graphical user interface development.