from db.db_connection import create_connection
from datetime import datetime, timedelta

# ============================================================
#   ADD NEW TASK
# ============================================================
def add_task(user_id, title, description, due_date):
    """
    Inserts a new task into the database for the given user.
    """
    conn = create_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO tasks (user_id, title, description, due_date, status)
        VALUES (%s, %s, %s, %s, %s)
    """
    values = (user_id, title, description, due_date, "Pending")

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


# ============================================================
#   FETCH ALL TASKS
# ============================================================
def get_tasks(user_id):
    """
    Fetches all tasks for a user.
    Returns:
      - tasks_list: list of task dictionaries
      - tasks_dict: {task_id: task_data}
    """
    conn = create_connection()
    cursor = conn.cursor()

    query = """
        SELECT task_id, title, description, due_date, status
        FROM tasks
        WHERE user_id = %s
        ORDER BY due_date ASC
    """
    cursor.execute(query, (user_id,))

    rows = cursor.fetchall()

    # Python data structures used here
    tasks_list = []      # list of all tasks
    tasks_dict = {}      # task_id → task data

    for row in rows:
        task_id, title, description, due_date, status = row

        task_data = {
            "task_id": task_id,
            "title": title,
            "description": description,
            "due_date": due_date,
            "status": status
        }

        tasks_list.append(task_data)
        tasks_dict[task_id] = task_data

    cursor.close()
    conn.close()

    return tasks_list, tasks_dict


# ============================================================
#   UPDATE ONLY STATUS
# ============================================================
def update_status(task_id, new_status):
    """
    Updates only the status of a task.
    """
    conn = create_connection()
    cursor = conn.cursor()

    query = "UPDATE tasks SET status = %s WHERE task_id = %s"
    cursor.execute(query, (new_status, task_id))
    conn.commit()

    cursor.close()
    conn.close()


# ============================================================
#   DELETE TASK
# ============================================================
def delete_task(task_id):
    """
    Deletes a task from the database.
    """
    conn = create_connection()
    cursor = conn.cursor()

    query = "DELETE FROM tasks WHERE task_id = %s"
    cursor.execute(query, (task_id,))
    conn.commit()

    cursor.close()
    conn.close()


# ============================================================
#   UPDATE ALL TASK FIELDS
# ============================================================
def update_task_details(task_id, new_title, new_desc, new_due, new_status):
    """
    Updates title, description, due date, and status of the task.
    """
    conn = create_connection()
    cursor = conn.cursor()

    query = """
        UPDATE tasks
        SET title = %s, description = %s, due_date = %s, status = %s
        WHERE task_id = %s
    """
    values = (new_title, new_desc, new_due, new_status, task_id)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


# ============================================================
#   REMINDER HELPER
# ============================================================
def get_due_soon_tasks(user_id):
    """
    Returns two lists:
      - due_today: tasks due today
      - due_tomorrow: tasks due tomorrow
    """
    tasks_list, _ = get_tasks(user_id)

    today = datetime.today().date()
    tomorrow = today + timedelta(days=1)

    due_today = []
    due_tomorrow = []

    for task in tasks_list:
        try:
            due_date = datetime.strptime(str(task["due_date"]), "%Y-%m-%d").date()
        except:
            continue

        if due_date == today:
            due_today.append(task)

        if due_date == tomorrow:
            due_tomorrow.append(task)

    return due_today, due_tomorrow
