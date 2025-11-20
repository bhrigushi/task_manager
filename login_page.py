import tkinter as tk
from tkinter import messagebox
from db.db_connection import create_connection
import hashlib

# -----------------------------------------------------
# Hash passwords using SHA-256
# -----------------------------------------------------
def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


class LoginPage(tk.Frame):
    """
    Login page where the user can log in or register.
    """

    def __init__(self, master, on_login_success):
        super().__init__(master)

        self.master = master
        self.on_login_success = on_login_success   # callback used after login

        self.configure(bg="#fff4fb")   # soft pink background
        self.build_ui()                # build interface

    # -----------------------------------------------------
    # Build UI layout
    # -----------------------------------------------------
    def build_ui(self):

        # -------- Header --------
        header = tk.Frame(self, bg="#ffc6dd", height=80)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="✨ MyTask — To-Do Manager ✨",
            font=("Helvetica", 20, "bold"),
            bg="#ffc6dd"
        )
        title.pack(pady=20)

        # -------- Login Form --------
        form = tk.Frame(self, bg="#fff4fb", padx=30, pady=20)
        form.pack(pady=15)

        tk.Label(form, text="Username", bg="#fff4fb", font=("Helvetica", 12)).grid(row=0, column=0, sticky="w")
        self.username_entry = tk.Entry(form, width=28, bd=2, relief="groove")
        self.username_entry.grid(row=1, column=0, pady=(0, 12))

        tk.Label(form, text="Password", bg="#fff4fb", font=("Helvetica", 12)).grid(row=2, column=0, sticky="w")
        self.password_entry = tk.Entry(form, width=28, bd=2, relief="groove", show="*")
        self.password_entry.grid(row=3, column=0, pady=(0, 12))

        # -------- Buttons --------
        btn_frame = tk.Frame(self, bg="#fff4fb")
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame,
            text="Login",
            width=12,
            command=self.login,
            bg="#ff8fb8",
            activebackground="#ff759e",
            relief="raised"
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            btn_frame,
            text="Register",
            width=12,
            command=self.register,
            bg="#ffd18f",
            activebackground="#ffc06c",
            relief="raised"
        ).grid(row=0, column=1, padx=8)

        tk.Label(
            self,
            text="(Use Register to create a new account)",
            bg="#fff4fb",
            font=("Helvetica", 9, "italic")
        ).pack(pady=(8, 0))

    # -----------------------------------------------------
    # Register a new user
    # -----------------------------------------------------
    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Missing", "Enter username and password to register.")
            return

        conn = create_connection()
        if not conn:
            messagebox.showerror("DB Error", "Cannot connect to database.")
            return

        cursor = conn.cursor()

        # check if user exists
        cursor.execute("SELECT id FROM users WHERE username=%s", (username,))
        if cursor.fetchone():
            messagebox.showinfo("Exists", "Username already exists. Try Login.")
            cursor.close()
            conn.close()
            return

        # insert user
        hashed = hash_text(password)
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, hashed)
        )
        conn.commit()

        cursor.close()
        conn.close()

        messagebox.showinfo("Success", "Account created! You can now login.")

    # -----------------------------------------------------
    # Login an existing user
    # -----------------------------------------------------
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Missing", "Enter username and password.")
            return

        conn = create_connection()
        if not conn:
            messagebox.showerror("DB Error", "Cannot connect to database.")
            return

        cursor = conn.cursor()
        cursor.execute("SELECT id, password FROM users WHERE username=%s", (username,))
        row = cursor.fetchone()

        cursor.close()
        conn.close()

        if not row:
            messagebox.showerror("Not found", "Username not found.")
            return

        user_id, stored_hash = row

        # verify password
        if stored_hash != hash_text(password):
            messagebox.showerror("Wrong", "Incorrect password.")
            return

        # login success
        self.on_login_success(user_id, username)
