from datetime import date

from modules.storage import load_tasks, save_tasks
from modules.validators import (
    validate_task_name,
    validate_category,
    validate_priority,
    validate_deadline
)


def add_task(task_name, category, priority, deadline):
    tasks = load_tasks()

    task_name = validate_task_name(task_name)
    category = validate_category(category)
    priority = validate_priority(priority)
    deadline = validate_deadline(deadline)

    if tasks:
        task_id = max(int(task["task_id"]) for task in tasks) + 1
    else:
        task_id = 1

    new_task = {
        "task_id": str(task_id),
        "task_name": task_name,
        "category": category,
        "priority": priority,
        "deadline": deadline,
        "status": "Pending",
        "created_date": date.today().isoformat()
    }

    tasks.append(new_task)

    if save_tasks(tasks):
        return new_task

    return None


def view_tasks():
    return load_tasks()


def search_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["task_id"] == str(task_id):
            return task

    return None


def update_task(task_id, task_name=None, category=None,
                priority=None, deadline=None, status=None):

    tasks = load_tasks()

    for task in tasks:
        if task["task_id"] == str(task_id):

            if task_name is not None:
                task["task_name"] = validate_task_name(task_name)

            if category is not None:
                task["category"] = validate_category(category)

            if priority is not None:
                task["priority"] = validate_priority(priority)

            if deadline is not None:
                task["deadline"] = validate_deadline(deadline)

            if status is not None:
                from modules.validators import validate_status
                task["status"] = validate_status(status)

            return save_tasks(tasks)

    return False


def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [
        task for task in tasks
        if task["task_id"] != str(task_id)
    ]

    if len(tasks) == len(updated_tasks):
        return False

    return save_tasks(updated_tasks)


def mark_completed(task_id):
    return update_task(task_id, status="Completed")