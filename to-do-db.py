


from flask import Flask, render_template,request , url_for ,  redirect

from datetime import datetime
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY , task TEXT)''')
    conn.commit()
    conn.close()

init_db()

def get_tasks():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('SELECT task FROM TASKS')
    tasks = [row[0] for row in c.fetchall()]
    conn.close()
    return tasks

def add_task_to_db(task):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('INSERT INTO tasks(task) VALUES (?)' , (task , ))
    conn.commit()
    conn.close()

def delete_task_from_db(task_id):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('DELETE FROM tasks WHERE id = ? ', (task_id +1,))
    conn.commit()
    conn.close()

def clear_tasks_in_db():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('DELETE FROM tasks ')
    conn.commit()
    conn.close()

@app.route("/")
def index():
    now = datetime.now().strftime("%d-%b-%Y | %H-%M-%S")
    tasks = get_tasks()
    return render_template("to-do.html" , task=tasks , now=now)
    
@app.post("/add")
def add():
    task = request.form["task"]
    if task:
        add_task_to_db(task)
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    tasks = get_tasks()
    if 0<=task_id < len(tasks):
        delete_task_from_db(task_id)
    return redirect(url_for("index"))

@app.route("/clear")
def clear_task():
    clear_tasks_in_db()
    return redirect(url_for("index"))


if __name__ == '__main__':
    app.run(debug = True)
