from flask import Flask, render_template, request

app = Flask(__name__)

# TEMP storage (Day 3)
attendance_records = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/mark')
def mark():
    return render_template('mark_attendance.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    roll = request.form['roll']
    status = request.form['status']

    record = {
        'name': name,
        'roll': roll,
        'status': status
    }

    attendance_records.append(record)

    return render_template('result.html')

@app.route('/view')
def view():
    return render_template(
        'view_attendance.html',
        records=attendance_records
    )

if __name__ == '__main__':
    app.run(debug=True)







