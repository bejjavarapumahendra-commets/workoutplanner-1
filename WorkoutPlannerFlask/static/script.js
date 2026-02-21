function addWorkout() {
    const name = document.getElementById('name').value;
    const duration = document.getElementById('duration').value;
    const date = document.getElementById('date').value;
    
    if (!name || !duration || !date) {
        alert('Please fill all fields');
        return;
    }
    
    fetch('/add_workout', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({name, duration, date})
    }).then(() => {
        loadWorkouts();
        // Clear inputs
        document.getElementById('name').value = '';
        document.getElementById('duration').value = '';
        document.getElementById('date').value = '';
    });
}

function loadWorkouts() {
    fetch('/get_workouts')
        .then(res => res.json())
        .then(data => {
            const list = document.getElementById('list');
            list.innerHTML = '';
            data.forEach(w => {
                const item = document.createElement('li');
                item.className = 'list-group-item';
                item.textContent = `${w.name} - ${w.duration} min on ${w.date}`;
                list.appendChild(item);
            });
        });
}

function generatePlan() {
    const goal = document.getElementById('goal').value;
    if (!goal) {
        alert('Please enter a goal');
        return;
    }
    
    fetch('/ai_plan', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({goal})
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById('ai_output').textContent = data.plan;
    });
}

// Load workouts when page loads
document.addEventListener('DOMContentLoaded', loadWorkouts);