from flask import Flask, render_template,request , url_for ,  redirect

from datetime import datetime

app = Flask(__name__) 

task = []

@app.route("/")
def index():
    now = datetime.now().strftime("%d-%b-%Y | %H-%H-%S")
    return render_template("to-do.html" , task=task , now=now)
    
@app.post("/add")
def add_task():
    tasks = request.form.get("task")
    if tasks:
        task.append(tasks)
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0<=task_id < len(task):
        task.pop(task_id)
    return redirect(url_for("index"))

@app.route("/clear")
def clear_task():
    task.clear()
    return redirect(url_for("index"))


if __name__ == '__main__':
    app.run(debug = True)
