import tkinter as tk
from tkinter import messagebox
from logic.task_operations import get_tasks
from win10toast import ToastNotifier
import datetime


class Dashboard(tk.Frame):
    """
    Dashboard Screen
    - Welcomes the user
    - Shows main navigation buttons (Add Task, View Tasks, Logout)
    - Runs reminders for overdue & due-soon tasks
    """

    def __init__(self, master, user_id, username):
        super().__init__(master)

        self.master = master
        self.user_id = user_id
        self.username = username

        # Background color for entire page
        self.configure(bg="#fff0f6")

        # Build UI layout
        self.build_ui()

        # Show due-date reminders every time dashboard opens
        self.check_due_tasks()

    # =====================================================
    #   REMINDER CHECKER
    # =====================================================
    def check_due_tasks(self):
        """
        Checks the user's tasks and shows reminders for:
        - Overdue tasks
        - Tasks due today
        - Tasks due tomorrow
        """

        try:
            # Fetch all tasks for this user
            tasks_list, _ = get_tasks(self.user_id)

            popup_msgs = []
            today = datetime.date.today()
            tomorrow = today + datetime.timedelta(days=1)

            # Loop through each task
            for task in tasks_list:
                raw_date = task["due_date"]

                # If MySQL returned a date object → use it directly
                if isinstance(raw_date, datetime.date):
                    due_date = raw_date
                else:
                    # Convert string → date
                    due_date = datetime.datetime.strptime(
                        raw_date, "%Y-%m-%d"
                    ).date()

                # Categorize reminders
                if due_date < today:
                    popup_msgs.append(f"Overdue: {task['title']} (Due: {due_date})")
                elif due_date == today:
                    popup_msgs.append(f"Due Today: {task['title']}")
                elif due_date == tomorrow:
                    popup_msgs.append(f"Due Tomorrow: {task['title']}")

            # If any reminders exist → show popup + windows toast
            if popup_msgs:
                final_msg = "\n".join(popup_msgs)

                # Tkinter popup
                messagebox.showinfo("Task Reminder", final_msg)

                # Windows toast notification (if available)
                try:
                    ToastNotifier().show_toast(
                        "Task Reminder",
                        final_msg,
                        duration=5,
                        threaded=True
                    )
                except:
                    pass  # ignore if not supported

        except Exception as e:
            print("Reminder error:", e)

    # =====================================================
    #   BUILD UI SECTION
    # =====================================================
    def build_ui(self):

        # ===== HEADER BAR =====
        header = tk.Frame(self, bg="#ff9ecf", height=90)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text=f"✨ Welcome, {self.username}! ✨",
            font=("Helvetica", 24, "bold"),
            bg="#ff9ecf",
            fg="white"
        )
        title.pack(pady=20)

        # ===== MAIN BUTTON FRAME =====
        self.btn_frame = tk.Frame(self, bg="#fff4fb")
        self.btn_frame.pack(pady=60)

        # Create buttons using helper for consistent style
        add_btn = self.create_btn("➕ Add New Task", "#ff7eb9", self.open_add_task)
        view_btn = self.create_btn("📋 View Tasks", "#ffb86c", self.open_view_tasks)
        logout_btn = self.create_btn("🚪 Logout", "#ff6b6b", self.logout)

        # Place buttons with spacing
        add_btn.pack(pady=15)
        view_btn.pack(pady=15)
        logout_btn.pack(pady=15)

    # =====================================================
    #   CUTE BUTTON HELPER WITH HOVER EFFECT
    # =====================================================
    def create_btn(self, text, color, command):
        """
        Creates a pretty rounded button with hover effect.
        All major buttons in dashboard use this helper.
        """

        btn = tk.Button(
            self.btn_frame,
            text=text,
            font=("Helvetica", 16, "bold"),
            width=18,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=command
        )

        # Hover effect to slightly darken the color
        def on_enter(e): btn.config(bg=self.darken(color))
        def on_leave(e): btn.config(bg=color)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        return btn

    # Darkens color by modifying hex value (simple trick)
    def darken(self, color):
        return color[:-2] + "a0"

    # =====================================================
    #   PAGE NAVIGATION
    # =====================================================
    def open_add_task(self):
        """Navigate to Add Task Page."""
        from gui.add_task import AddTaskPage
        self.destroy()
        AddTaskPage(self.master, self.user_id).pack(fill="both", expand=True)

    def open_view_tasks(self):
        """Navigate to View Tasks Page."""
        from gui.view_tasks import ViewTasksPage
        self.destroy()
        ViewTasksPage(self.master, self.user_id).pack(fill="both", expand=True)

    def logout(self):
        """Close the entire application."""
        self.master.destroy()
