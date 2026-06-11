from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []
task_id = 1


@app.route('/')
def home():
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add_task():
    global task_id

    task_name = request.form['task']

    if task_name:
        tasks.append({
            "id": task_id,
            "name": task_name
        })
        task_id += 1

    return redirect(url_for('home'))


@app.route('/delete/<int:id>')
def delete_task(id):

    global tasks

    tasks = [task for task in tasks if task["id"] != id]

    return redirect(url_for('home'))


@app.route('/edit/<int:id>')
def edit_task(id):

    task = next(
        (task for task in tasks if task["id"] == id),
        None
    )

    return render_template(
        'edit.html',
        task=task
    )


@app.route('/update/<int:id>', methods=['POST'])
def update_task(id):

    for task in tasks:
        if task["id"] == id:
            task["name"] = request.form['task']
            break

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)