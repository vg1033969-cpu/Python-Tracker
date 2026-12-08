from datetime import datetime


def validate_task_name(name):
    if not name.strip():
        raise ValueError("Task name cannot be empty.")

    return name.strip()


def validate_category(category):
    valid_categories = ["Study", "Personal", "Work", "Other"]

    if category not in valid_categories:
        raise ValueError("Invalid category.")

    return category


def validate_priority(priority):
    valid_priorities = ["High", "Medium", "Low"]

    if priority not in valid_priorities:
        raise ValueError("Invalid priority.")

    return priority


def validate_deadline(deadline):
    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Deadline must be in YYYY-MM-DD format.")

    return deadline


def validate_status(status):
    valid_statuses = ["Pending", "In Progress", "Completed"]

    if status not in valid_statuses:
        raise ValueError("Invalid task status.")

    return status