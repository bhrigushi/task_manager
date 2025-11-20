import tkinter as tk
from tkinter import messagebox
from logic.task_operations import get_tasks, delete_task, update_task_details
from gui.dashboard import Dashboard
import datetime

# -----------------------------
# Theme / Color Variables
# -----------------------------
BG = "#fff4fb"
CARD_BG = "#fff"
CARD_BORDER = "#ffd6e7"
TITLE_PINK = "#ff9ecf"
BTN_PINK = "#ff7eb9"
BTN_PEACH = "#ffb86c"
GREEN = "#b6fcd5"
GREY = "#f2f2f2"
TEXT = "#222" 


class ViewTasksPage(tk.Frame):
    """
    View Tasks Page
    - Shows tasks in scrollable card layout
    - Allows sorting, filtering, editing, deleting & marking completed
    """

    def __init__(self, master, user_id):
        super().__init__(master)

        self.master = master
        self.user_id = user_id

        # Store tasks in dictionary for easy access
        self.tasks_dict = {}

        # Default filter & sort
        self.current_filter = "all"       # all / pending / completed
        self.current_sort = "oldest"      # oldest / newest

        self.configure(bg=BG)

        # Build UI components
        self.build_ui()

        # Load tasks for this user
        self.load_tasks()

    # ============================================================
    #   BUILD UI
    # ============================================================
    def build_ui(self):

        # ---------- Header ----------
        header = tk.Frame(self, bg=TITLE_PINK, height=72)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="📝 Your Tasks",
            font=("Helvetica", 20, "bold"),
            bg=TITLE_PINK,
            fg="white"
        )
        title.pack(pady=18)

        # ---------- Top Controls: Sort + Filter + Back ----------
        controls = tk.Frame(self, bg=BG)
        controls.pack(fill="x", padx=20, pady=(12, 6))

        # Sort buttons (left)
        left = tk.Frame(controls, bg=BG)
        left.pack(side="left")

        tk.Button(left, text="↑ Oldest", bg=GREY, command=self.sort_oldest_first).pack(side="left", padx=6)
        tk.Button(left, text="↓ Newest", bg=GREY, command=self.sort_newest_first).pack(side="left", padx=6)

        # Filter buttons (middle)
        mid = tk.Frame(controls, bg=BG)
        mid.pack(side="left", padx=30)

        tk.Button(mid, text="All", bg="#ffd6e7", width=10, command=self.show_all).pack(side="left", padx=3)
        tk.Button(mid, text="Pending", bg=GREEN, width=10, command=self.show_pending).pack(side="left", padx=3)
        tk.Button(mid, text="Completed", bg=BTN_PEACH, width=10, command=self.show_completed).pack(side="left", padx=3)

        # Back button (right)
        right = tk.Frame(controls, bg=BG)
        right.pack(side="right")
        tk.Button(right, text="← Back", bg="#ffd6e7", command=self.go_back).pack()

        # ---------- Scrollable Task Cards Area ----------
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True, padx=16, pady=(6, 16))

        self.canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
        vsb = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=vsb.set)

        vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # inner frame for cards
        self.cards_frame = tk.Frame(self.canvas, bg=BG)
        self.canvas.create_window((0, 0), window=self.cards_frame, anchor="nw")

        # dynamic scroll region update
        self.cards_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    # Smooth scrolling
    def _on_mousewheel(self, event):
        if event.delta:
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        else:
            self.canvas.yview_scroll(1 if event.num == 5 else -1, "units")

    # ============================================================
    #   LOAD TASKS + RENDER CARDS
    # ============================================================
    def clear_cards(self):
        """Removes all displayed task cards before reloading."""
        for w in self.cards_frame.winfo_children():
            w.destroy()

    def load_tasks(self):
        """Fetch tasks → Apply filters + sorting → Display cards."""
        self.clear_cards()

        tasks_list, tasks_dict = get_tasks(self.user_id)
        self.tasks_dict = tasks_dict

        # If no tasks exist
        if not tasks_list:
            empty = tk.Label(self.cards_frame, text="No tasks found 🥺", bg=BG, fg=TEXT, font=("Helvetica", 14))
            empty.pack(pady=40)
            return

        # ----- Apply Filter -----
        if self.current_filter == "pending":
            tasks_list = [t for t in tasks_list if t["status"].lower() == "pending"]
        elif self.current_filter == "completed":
            tasks_list = [t for t in tasks_list if t["status"].lower() == "completed"]

        # ----- Apply Sorting -----
        def normalize_due(d):
            """Converts various due_date formats into proper date object."""
            if isinstance(d, datetime.date):
                return d
            try:
                return datetime.datetime.strptime(d, "%Y-%m-%d").date()
            except:
                return datetime.date.max

        tasks_list.sort(
            key=lambda x: normalize_due(x["due_date"]),
            reverse=(self.current_sort == "newest")
        )

        # ----- Render cards -----
        for task in tasks_list:
            self._create_task_card(task)

    def _create_task_card(self, task):
        """Creates a beautifully styled task card."""

        # Card container
        card = tk.Frame(
            self.cards_frame,
            bg=CARD_BG,
            bd=2,
            relief="flat",
            highlightbackground=CARD_BORDER,
            highlightthickness=2
        )
        card.pack(fill="x", padx=8, pady=8)

        # ----- Title Row -----
        top = tk.Frame(card, bg=CARD_BG)
        top.pack(fill="x", padx=10, pady=(8, 4))

        title = tk.Label(top, text=task["title"], font=("Helvetica", 14, "bold"), bg=CARD_BG, fg=TEXT)
        title.pack(side="left")

        # Status badge
        status = task["status"].lower()
        badge_color = GREEN if status == "pending" else BTN_PEACH

        badge = tk.Label(top, text=status.capitalize(), bg=badge_color, fg="#000",
                         font=("Helvetica", 10, "bold"), padx=8, pady=4)
        badge.pack(side="right")

        # ----- Description -----
        desc = tk.Label(
            card,
            text=task["description"],
            bg=CARD_BG,
            fg="#444",
            font=("Helvetica", 11),
            wraplength=720,
            justify="left"
        )
        desc.pack(fill="x", padx=10, pady=(0, 6))

        # ----- Bottom Row: Due Date + Buttons -----
        bottom = tk.Frame(card, bg=CARD_BG)
        bottom.pack(fill="x", padx=10, pady=(6, 10))

        # format due date
        raw = task["due_date"]
        due = raw.strftime("%Y-%m-%d") if isinstance(raw, datetime.date) else str(raw)

        due_lbl = tk.Label(bottom, text=f"📅 Due: {due}", bg=CARD_BG, fg="#666", font=("Helvetica", 11))
        due_lbl.pack(side="left")

        # action buttons
        btns = tk.Frame(bottom, bg=CARD_BG)
        btns.pack(side="right")

        tk.Button(btns, text="✓", bg=GREEN, width=4,
                  command=lambda id=task["task_id"]: self._mark_completed(id)).pack(side="left", padx=4)

        tk.Button(btns, text="✏", bg="#fdd7aa", width=4,
                  command=lambda id=task["task_id"]: self._open_edit(id)).pack(side="left", padx=4)

        tk.Button(btns, text="🗑", bg="#ff9ecf", width=4,
                  command=lambda id=task["task_id"]: self._confirm_delete(id)).pack(side="left", padx=4)

    # ============================================================
    #   ACTIONS: COMPLETE / DELETE / EDIT
    # ============================================================
    def _mark_completed(self, task_id):
        """Marks the task as completed."""
        try:
            update_task_details(task_id, None, None, None, "Completed")
            messagebox.showinfo("Done", "Task marked completed.")
            self.load_tasks()
        except Exception as e:
            messagebox.showerror("Error", f"Couldn't mark completed: {e}")

    def _confirm_delete(self, task_id):
        """Shows confirmation before deleting."""
        ok = messagebox.askyesno("Delete", "Delete this task?")
        if not ok:
            return

        try:
            delete_task(task_id)
            messagebox.showinfo("Deleted", "Task deleted.")
            self.load_tasks()
        except Exception as e:
            messagebox.showerror("Error", f"Couldn't delete: {e}")

    def _open_edit(self, task_id):
        """Opens editable popup window for a task."""

        task = self.tasks_dict.get(task_id)
        if not task:
            messagebox.showerror("Error", "Task not found.")
            return

        # Popup window
        edit_win = tk.Toplevel(self)
        edit_win.title("Edit Task")
        edit_win.configure(bg=BG)
        edit_win.geometry("460x420")

        frame = tk.Frame(edit_win, bg="white", highlightbackground=CARD_BORDER, highlightthickness=2)
        frame.pack(padx=16, pady=20, fill="both", expand=True)

        # Title
        tk.Label(frame, text="Title", bg="white").pack(anchor="w", padx=10, pady=(10,2))
        title_e = tk.Entry(frame, width=45)
        title_e.pack(padx=10)
        title_e.insert(0, task["title"])

        # Description
        tk.Label(frame, text="Description", bg="white").pack(anchor="w", padx=10, pady=(10,2))
        desc_e = tk.Text(frame, height=6, width=45)
        desc_e.pack(padx=10)
        desc_e.insert("1.0", task["description"])

        # Due Date
        tk.Label(frame, text="Due Date (YYYY-MM-DD)", bg="white").pack(anchor="w", padx=10, pady=(10,2))
        due_e = tk.Entry(frame, width=20)
        due_e.pack(padx=10, pady=(0,8))
        due_e.insert(0, str(task["due_date"]))

        # Status Dropdown
        tk.Label(frame, text="Status", bg="white").pack(anchor="w", padx=10, pady=(6,2))
        status_var = tk.StringVar(frame)
        status_var.set(task["status"])
        tk.OptionMenu(frame, status_var, "Pending", "Completed").pack(padx=10)

        # Save changes
        def save_and_close():
            new_title = title_e.get().strip()
            new_desc = desc_e.get("1.0", tk.END).strip()
            new_due = due_e.get().strip()
            new_status = status_var.get().strip()

            if not new_title or not new_due:
                messagebox.showwarning("Missing", "Title and Due Date required.")
                return

            try:
                update_task_details(task_id, new_title, new_desc, new_due, new_status)
                messagebox.showinfo("Saved", "Task updated!")
                edit_win.destroy()
                self.load_tasks()
            except Exception as e:
                messagebox.showerror("Error", f"Couldn't save: {e}")

        tk.Button(frame, text="Save Changes", bg=BTN_PEACH, command=save_and_close).pack(pady=12)

    # ============================================================
    #   FILTER + SORT WRAPPERS
    # ============================================================
    def show_all(self):
        self.current_filter = "all"
        self.load_tasks()

    def show_pending(self):
        self.current_filter = "pending"
        self.load_tasks()

    def show_completed(self):
        self.current_filter = "completed"
        self.load_tasks()

    def sort_oldest_first(self):
        self.current_sort = "oldest"
        self.load_tasks()

    def sort_newest_first(self):
        self.current_sort = "newest"
        self.load_tasks()

    # ============================================================
    #   Back to Dashboard
    # ============================================================
    def go_back(self):
        """Return back to dashboard."""
        self.destroy()
        Dashboard(self.master, self.user_id, "User").pack(fill="both", expand=True)
