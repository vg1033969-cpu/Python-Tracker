import csv
import os

FILE_PATH = "data/tasks.csv"

FIELDNAMES = [
    "task_id",
    "task_name",
    "category",
    "priority",
    "deadline",
    "status",
    "created_date"
]


def load_tasks():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except (OSError, csv.Error) as error:
        print("Error loading tasks:", error)
        return []


def save_tasks(tasks):
    try:
        with open(FILE_PATH, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

            writer.writeheader()
            writer.writerows(tasks)

        return True

    except (OSError, csv.Error) as error:
        print("Error saving tasks:", error)
        return False