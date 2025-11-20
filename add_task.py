import tkinter as tk
from tkinter import messagebox
from logic.task_operations import add_task
from gui.dashboard import Dashboard


class AddTaskPage(tk.Frame):
    """
    Add Task Page
    Allows the user to enter a new task with title, description and due date.
    """

    def __init__(self, master, user_id):
        super().__init__(master)

        self.master = master
        self.user_id = user_id

        # Set page background
        self.configure(bg="#fff5fa")

        # Build interface
        self.build_ui()

    # =====================================================
    #   BUILD UI SECTION
    # =====================================================
    def build_ui(self):

        # --------------------------
        # HEADER BAR
        # --------------------------
        header = tk.Frame(self, bg="#ff8fc7", height=80)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="➕ Add New Task",
            font=("Helvetica", 22, "bold"),
            bg="#ff8fc7",
            fg="white"
        )
        title.pack(pady=20)

        # --------------------------
        # FORM SECTION
        # --------------------------
        form = tk.Frame(self, bg="#fff5fa", padx=40, pady=30)
        form.pack()

        # ---- Task Title ----
        tk.Label(
            form, text="Task Title", bg="#fff5fa",
            font=("Helvetica", 12, "bold")
        ).grid(row=0, column=0, sticky="w")

        self.title_entry = tk.Entry(
            form, width=45, bd=2, relief="groove", font=("Helvetica", 11)
        )
        self.title_entry.grid(row=1, column=0, pady=(5, 15))

        # ---- Description ----
        tk.Label(
            form, text="Description", bg="#fff5fa",
            font=("Helvetica", 12, "bold")
        ).grid(row=2, column=0, sticky="w")

        self.desc_entry = tk.Text(
            form, width=45, height=5, bd=2, relief="groove", font=("Helvetica", 11)
        )
        self.desc_entry.grid(row=3, column=0, pady=(5, 15))

        # ---- Due Date ----
        tk.Label(
            form,
            text="Due Date (YYYY-MM-DD)",
            bg="#fff5fa",
            font=("Helvetica", 12, "bold")
        ).grid(row=4, column=0, sticky="w")

        self.date_entry = tk.Entry(
            form, width=45, bd=2, relief="groove", font=("Helvetica", 11)
        )
        self.date_entry.grid(row=5, column=0, pady=(5, 15))

        # --------------------------
        # BUTTON FRAME
        # --------------------------
        btn_frame = tk.Frame(self, bg="#fff5fa")
        btn_frame.pack(pady=25)

        # Save Task button
        save_btn = tk.Button(
            btn_frame,
            text="💾 Save Task",
            width=16,
            font=("Helvetica", 13, "bold"),
            bg="#ff75b5",
            fg="white",
            activebackground="#ff5ea5",
            cursor="hand2",
            relief="flat",
            command=self.save_task
        )
        save_btn.grid(row=0, column=0, padx=10, ipady=4)

        # Back button
        back_btn = tk.Button(
            btn_frame,
            text="⬅ Back",
            width=16,
            font=("Helvetica", 13, "bold"),
            bg="#ffd7e8",
            activebackground="#ffc1dc",
            cursor="hand2",
            relief="flat",
            command=self.go_back
        )
        back_btn.grid(row=0, column=1, padx=10, ipady=4)

        # Hover Effects (makes UI feel alive)
        def enter1(e): save_btn.config(bg="#ff5ea5")
        def leave1(e): save_btn.config(bg="#ff75b5")
        save_btn.bind("<Enter>", enter1)
        save_btn.bind("<Leave>", leave1)

        def enter2(e): back_btn.config(bg="#ffc1dc")
        def leave2(e): back_btn.config(bg="#ffd7e8")
        back_btn.bind("<Enter>", enter2)
        back_btn.bind("<Leave>", leave2)

    # =====================================================
    #   SAVE TASK FUNCTION
    # =====================================================
    def save_task(self):
        """
        Validates input fields and saves task into database.
        """

        title = self.title_entry.get().strip()
        desc = self.desc_entry.get("1.0", tk.END).strip()
        due_date = self.date_entry.get().strip()

        # Check empty fields
        if not title or not desc or not due_date:
            messagebox.showwarning("Missing Fields", "Please fill all fields.")
            return

        # Add task to DB
        try:
            add_task(self.user_id, title, desc, due_date)
            messagebox.showinfo("Success", "Task added successfully!")
            self.go_back()

        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

    # =====================================================
    #   BACK TO DASHBOARD
    # =====================================================
    def go_back(self):
        """Return to Dashboard."""
        self.destroy()
        Dashboard(self.master, self.user_id, "User").pack(fill="both", expand=True)
