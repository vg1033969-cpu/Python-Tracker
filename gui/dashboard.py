import tkinter as tk
from tkinter import ttk, messagebox
from modules.task_manager import (
    add_task, view_tasks, update_task,
    delete_task, mark_completed
)
from modules.analytics import (
    get_productivity_summary,
    generate_status_chart,
    generate_category_chart,
    generate_priority_chart
)


class Dashboard(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Productivity Tracker")
        self.geometry("1150x750")
        self.minsize(950, 650)
        self.configure(bg="#121826")

        self.create_styles()
        self.create_header()
        self.create_dashboard()

        self.refresh_all()

    def create_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1C2536",
            foreground="white",
            fieldbackground="#1C2536",
            rowheight=30
        )

        style.configure(
            "Treeview.Heading",
            background="#263449",
            foreground="white",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")]
        )

    def create_header(self):
        header = tk.Frame(self, bg="#1C2536", height=75)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="PRODUCTIVITY TRACKER",
            font=("Arial", 20, "bold"),
            fg="#60A5FA",
            bg="#1C2536"
        ).pack(side="left", padx=30, pady=20)

        tk.Label(
            header,
            text="Manage your time. Achieve your goals.",
            font=("Arial", 10),
            fg="#A0AEC0",
            bg="#1C2536"
        ).pack(side="right", padx=30)

    def create_dashboard(self):
        main = tk.Frame(self, bg="#121826")
        main.pack(fill="both", expand=True, padx=30, pady=20)

        tk.Label(
            main,
            text="Dashboard",
            font=("Arial", 25, "bold"),
            fg="white",
            bg="#121826"
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Here's an overview of your productivity.",
            font=("Arial", 11),
            fg="#A0AEC0",
            bg="#121826"
        ).pack(anchor="w", pady=(5, 20))

        cards = tk.Frame(main, bg="#121826")
        cards.pack(fill="x")

        self.stat_labels = {}

        for i, (key, title) in enumerate([
            ("total_tasks", "TOTAL TASKS"),
            ("completed", "COMPLETED"),
            ("pending", "PENDING"),
            ("in_progress", "IN PROGRESS")
        ]):
            self.stat_labels[key] = self.create_card(
                cards, title, i
            )

        buttons = tk.Frame(main, bg="#121826")
        buttons.pack(fill="x", pady=20)

        self.create_button(buttons, "Add Task", self.add_task_window)
        self.create_button(buttons, "Update Task", self.update_selected_task)
        self.create_button(buttons, "Delete Task", self.delete_selected_task)
        self.create_button(buttons, "Mark Completed", self.complete_selected_task)
        self.create_button(buttons, "Refresh", self.refresh_all)
        self.create_button(buttons, "Analytics", self.show_analytics)

        content = tk.Frame(main, bg="#1C2536")
        content.pack(fill="both", expand=True)

        tk.Label(
            content,
            text="Your Tasks",
            font=("Arial", 16, "bold"),
            fg="white",
            bg="#1C2536"
        ).pack(anchor="w", padx=15, pady=12)

        columns = (
            "task_id", "task_name", "category",
            "priority", "deadline", "status"
        )

        table_frame = tk.Frame(content, bg="#1C2536")
        table_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.task_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "task_id": "ID",
            "task_name": "Task Name",
            "category": "Category",
            "priority": "Priority",
            "deadline": "Deadline",
            "status": "Status"
        }

        for column, title in headings.items():
            self.task_tree.heading(column, text=title)

        self.task_tree.column("task_id", width=45, anchor="center")
        self.task_tree.column("task_name", width=250)
        self.task_tree.column("category", width=110, anchor="center")
        self.task_tree.column("priority", width=100, anchor="center")
        self.task_tree.column("deadline", width=120, anchor="center")
        self.task_tree.column("status", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.task_tree.yview
        )

        self.task_tree.configure(yscrollcommand=scrollbar.set)

        self.task_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_card(self, parent, title, column):
        card = tk.Frame(
            parent,
            bg="#1C2536",
            height=100
        )

        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )

        parent.grid_columnconfigure(column, weight=1)
        card.grid_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            fg="#A0AEC0",
            bg="#1C2536"
        ).pack(anchor="w", padx=15, pady=(15, 5))

        value = tk.Label(
            card,
            text="0",
            font=("Arial", 24, "bold"),
            fg="#60A5FA",
            bg="#1C2536"
        )

        value.pack(anchor="w", padx=15)

        return value

    def create_button(self, parent, text, command):
        tk.Button(
            parent,
            text=text,
            command=command,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=12,
            pady=9,
            cursor="hand2"
        ).pack(side="left", padx=4)

    def refresh_all(self):
        self.refresh_tasks()
        self.refresh_stats()

    def refresh_tasks(self):
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)

        for task in view_tasks():
            self.task_tree.insert(
                "",
                "end",
                values=(
                    task["task_id"],
                    task["task_name"],
                    task["category"],
                    task["priority"],
                    task["deadline"],
                    task["status"]
                )
            )

    def refresh_stats(self):
        summary = get_productivity_summary()

        if summary is None:
            summary = {
                "total_tasks": 0,
                "completed": 0,
                "pending": 0,
                "in_progress": 0
            }

        for key, label in self.stat_labels.items():
            label.config(text=str(summary[key]))

    def add_task_window(self):
        self.task_form("Add New Task")

    def task_form(self, title, task=None):
        window = tk.Toplevel(self)
        window.title(title)
        window.geometry("400x430")
        window.configure(bg="#1C2536")
        window.resizable(False, False)
        window.transient(self)
        window.grab_set()

        tk.Label(
            window,
            text=title,
            font=("Arial", 18, "bold"),
            fg="#60A5FA",
            bg="#1C2536"
        ).pack(pady=15)

        fields = {}

        def add_field(label, options=None, default=""):
            tk.Label(
                window,
                text=label,
                fg="white",
                bg="#1C2536",
                font=("Arial", 10)
            ).pack(anchor="w", padx=35, pady=(8, 3))

            if options:
                field = ttk.Combobox(
                    window,
                    values=options,
                    state="readonly"
                )
                field.set(default or options[0])
            else:
                field = tk.Entry(window, width=38)
                field.insert(0, default)

            field.pack(padx=35, fill="x")
            fields[label] = field

        add_field(
            "Task Name",
            default=task["task_name"] if task else ""
        )

        add_field(
            "Category",
            ["Study", "Personal", "Work", "Other"],
            task["category"] if task else "Study"
        )

        add_field(
            "Priority",
            ["High", "Medium", "Low"],
            task["priority"] if task else "Medium"
        )

        add_field(
            "Deadline (YYYY-MM-DD)",
            default=task["deadline"] if task else ""
        )

        def save():
            try:
                name = fields["Task Name"].get()
                category = fields["Category"].get()
                priority = fields["Priority"].get()
                deadline = fields["Deadline (YYYY-MM-DD)"].get()

                if task:
                    result = update_task(
                        task["task_id"],
                        task_name=name,
                        category=category,
                        priority=priority,
                        deadline=deadline
                    )
                    if not result:
                        raise ValueError("Could not update task.")

                else:
                    result = add_task(
                        name, category, priority, deadline
                    )
                    if result is None:
                        raise ValueError("Could not save task.")

                window.destroy()
                self.refresh_all()
                messagebox.showinfo(
                    "Success",
                    "Task saved successfully!",
                    parent=self
                )

            except ValueError as error:
                messagebox.showerror(
                    "Invalid Input",
                    str(error),
                    parent=window
                )

        tk.Button(
            window,
            text="Save Task",
            command=save,
            bg="#2563EB",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=20,
            pady=8
        ).pack(pady=20)

    def get_selected_task(self):
        selected = self.task_tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a task first.",
                parent=self
            )
            return None

        values = self.task_tree.item(selected[0], "values")

        return {
            "task_id": values[0],
            "task_name": values[1],
            "category": values[2],
            "priority": values[3],
            "deadline": values[4],
            "status": values[5]
        }

    def update_selected_task(self):
        task = self.get_selected_task()

        if task:
            self.task_form("Update Task", task)

    def delete_selected_task(self):
        task = self.get_selected_task()

        if not task:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete '{task['task_name']}'?",
            parent=self
        )

        if confirm:
            if delete_task(task["task_id"]):
                self.refresh_all()
                messagebox.showinfo(
                    "Deleted",
                    "Task deleted successfully!",
                    parent=self
                )

    def complete_selected_task(self):
        task = self.get_selected_task()

        if not task:
            return

        if mark_completed(task["task_id"]):
            self.refresh_all()
            messagebox.showinfo(
                "Success",
                "Task marked as completed!",
                parent=self
            )

    def show_analytics(self):
        summary = get_productivity_summary()

        if summary is None:
            messagebox.showinfo(
                "Analytics",
                "No tasks available for analysis.",
                parent=self
            )
            return

        try:
            generate_status_chart()
            generate_category_chart()
            generate_priority_chart()

            messagebox.showinfo(
                "Productivity Analytics",
                f"Total Tasks: {summary['total_tasks']}\n"
                f"Completed: {summary['completed']}\n"
                f"Pending: {summary['pending']}\n"
                f"In Progress: {summary['in_progress']}\n"
                f"Completion: {summary['completion_percentage']}%\n\n"
                "Charts saved in reports/charts/",
                parent=self
            )

        except Exception as error:
            messagebox.showerror(
                "Analytics Error",
                str(error),
                parent=self
            )


if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()