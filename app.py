from flask import Flask, render_template, request

app = Flask(__name__)

def get_min_marks(gp):
    if gp >= 10: return 90
    if gp >= 9:  return 80
    if gp >= 8:  return 70
    if gp >= 7:  return 60
    if gp >= 6:  return 50
    return 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        desired = float(request.form['desired_cgpa'])

        internals = {
            "CND": int(request.form['cnd']),
            "ATCD": int(request.form['atcd']),
            "Summer Internship-2": int(request.form['si2']),
            "PSP": int(request.form['psp']),
            "DBMS": int(request.form['dbms']),
            "CN Lab": int(request.form['cnlab']),
            "DBMS Lab": int(request.form['dbmslab']),
            "EVS": int(request.form['evs'])
        }

        python_lab = int(request.form['pythonlab'])

        easy_subjects = ["CND", "ATCD", "Summer Internship-2"]
        required = {}

        for subj, internal in internals.items():
            # New logic as per your latest command
            if desired >= 9.0:
                target_gp = 10 if subj in easy_subjects else 9
            elif desired >= 8.5:
                target_gp = 9 if subj in easy_subjects else 8
            elif desired >= 8.0:
                target_gp = 9 if subj in easy_subjects else 7
            elif desired >= 7.5:
                target_gp = 8 if subj in easy_subjects else 7
            elif desired >= 7.0:
                target_gp = 8 if subj in easy_subjects else 6
            else:
                target_gp = 6

            target_final = get_min_marks(target_gp)
            raw_needed = (target_final - internal) * 2
            external = max(40, raw_needed)      # Minimum 40 enforced
            external = min(100, external)
            required[subj] = int(round(external))

        result = {
            'desired_cgpa': desired,
            'required': required,
            'internals': internals,
            'python_lab': python_lab
        }

        return render_template('result.html', **result)

    except Exception as e:
        return "<h2>Invalid input! Please fill all fields correctly.</h2>", 400

if __name__ == "__main__":
    app.run(debug=True)
