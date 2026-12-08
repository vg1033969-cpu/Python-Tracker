import pandas as pd
import matplotlib.pyplot as plt
import os

from modules.storage import load_tasks


CHART_FOLDER = "reports/charts"


def get_productivity_summary():

    tasks = load_tasks()

    if not tasks:
        return None

    df = pd.DataFrame(tasks)

    total_tasks = len(df)

    completed = len(df[df["status"] == "Completed"])
    pending = len(df[df["status"] == "Pending"])
    in_progress = len(df[df["status"] == "In Progress"])

    completion_percentage = (completed / total_tasks) * 100

    summary = {
        "total_tasks": total_tasks,
        "completed": completed,
        "pending": pending,
        "in_progress": in_progress,
        "completion_percentage": round(completion_percentage, 2)
    }

    return summary


def get_category_analysis():

    tasks = load_tasks()

    if not tasks:
        return None

    df = pd.DataFrame(tasks)

    return df["category"].value_counts()


def get_priority_analysis():

    tasks = load_tasks()

    if not tasks:
        return None

    df = pd.DataFrame(tasks)

    return df["priority"].value_counts()


def generate_status_chart():

    tasks = load_tasks()

    if not tasks:
        print("No tasks available for analysis.")
        return False

    os.makedirs(CHART_FOLDER, exist_ok=True)

    df = pd.DataFrame(tasks)

    status_counts = df["status"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        status_counts,
        labels=status_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Task Status Distribution")

    plt.savefig(f"{CHART_FOLDER}/status_chart.png")
    plt.close()

    return True


def generate_category_chart():

    tasks = load_tasks()

    if not tasks:
        print("No tasks available for analysis.")
        return False

    os.makedirs(CHART_FOLDER, exist_ok=True)

    df = pd.DataFrame(tasks)

    category_counts = df["category"].value_counts()

    plt.figure(figsize=(8, 5))

    category_counts.plot(kind="bar")

    plt.title("Category-wise Task Distribution")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")

    plt.tight_layout()

    plt.savefig(f"{CHART_FOLDER}/category_chart.png")
    plt.close()

    return True


def generate_priority_chart():

    tasks = load_tasks()

    if not tasks:
        print("No tasks available for analysis.")
        return False

    os.makedirs(CHART_FOLDER, exist_ok=True)

    df = pd.DataFrame(tasks)

    priority_counts = df["priority"].value_counts()

    plt.figure(figsize=(8, 5))

    priority_counts.plot(kind="bar")

    plt.title("Priority-wise Task Distribution")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")

    plt.tight_layout()

    plt.savefig(f"{CHART_FOLDER}/priority_chart.png")
    plt.close()

    return True