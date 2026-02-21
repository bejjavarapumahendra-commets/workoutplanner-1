from flask import Flask, render_template, request, redirect, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
# Use environment variable for secret key in production
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-this')

# Use dictionary for users (in production, use a database)
users = {}
workouts = []

@app.route('/')
def home():
    if 'user' in session:
        return render_template('index.html')
    return redirect('/login')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']
        if u in users and check_password_hash(users[u], p):
            session['user'] = u
            return redirect('/')
    return render_template('login.html')

@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']
        if u and p:
            users[u] = generate_password_hash(p)
            return redirect('/login')
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

@app.route('/add_workout', methods=['POST'])
def add_workout():
    if 'user' not in session:
        return jsonify({"error": "Not logged in"}), 401
    data = request.get_json()
    # Add username to workout data
    data['username'] = session['user']
    workouts.append(data)
    return jsonify({"msg": "added"})

@app.route('/get_workouts')
def get_workouts():
    if 'user' not in session:
        return jsonify([])
    # Return only current user's workouts
    user_workouts = [w for w in workouts if w.get('username') == session['user']]
    return jsonify(user_workouts)

@app.route('/ai_plan', methods=['POST'])
def ai_plan():
    if 'user' not in session:
        return jsonify({"error": "Not logged in"}), 401
    goal = request.get_json()['goal']
    # Enhanced sample plan
    plan = f"AI Workout Plan for: {goal}\n\n"
    plan += "📅 Weekly Schedule:\n"
    plan += "Monday: Pushups (3 sets x 15 reps)\n"
    plan += "Tuesday: Squats (3 sets x 20 reps)\n"
    plan += "Wednesday: Rest\n"
    plan += "Thursday: Running (30 minutes)\n"
    plan += "Friday: Planks (3 sets x 60 seconds)\n"
    plan += "Saturday: Full body workout\n"
    plan += "Sunday: Rest\n\n"
    plan += "💡 Tip: Stay consistent and hydrate well!"
    return jsonify({"plan": plan})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)