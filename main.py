import tkinter as tk
from gui.login_page import LoginPage
from gui.dashboard import Dashboard

def open_dashboard(user_id, username):
    root.destroy()
    dash_root = tk.Tk()
    dash_root.title("MyTask — Dashboard")
    dash_root.geometry("800x600")
    Dashboard(dash_root, user_id, username).pack(fill="both", expand=True)
    dash_root.mainloop()

root = tk.Tk()
root.title("MyTask — Login")
root.geometry("420x360")

LoginPage(root, on_login_success=open_dashboard).pack(fill="both", expand=True)

root.mainloop()
