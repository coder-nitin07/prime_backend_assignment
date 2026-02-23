const API_BASE = "http://127.0.0.1:8000/api/v1";
const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "login.html";
}

const taskForm = document.getElementById("taskForm");
const taskList = document.getElementById("taskList");
const message = document.getElementById("message");

// Fetch tasks on page load
window.onload = fetchTasks;

async function fetchTasks() {
    const response = await fetch(`${API_BASE}/tasks/`, {
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    if (!response.ok) {
        window.location.href = "login.html";
        return;
    }

    const tasks = await response.json();

    taskList.innerHTML = "";

    tasks.forEach(task => {
        const li = document.createElement("li");
        li.innerHTML = `
            ${task.title}
            <button onclick="deleteTask(${task.id})">Delete</button>
        `;
        taskList.appendChild(li);
    });
}

// Create task
taskForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const title = document.getElementById("taskTitle").value;

    const response = await fetch(`${API_BASE}/tasks/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({ title })
    });

    const data = await response.json();

    if (response.ok) {
        message.style.color = "green";
        message.textContent = "Task created!";
        taskForm.reset();
        fetchTasks();
    } else {
        message.style.color = "red";
        message.textContent = data.error?.message || "Error creating task";
    }
});

// Delete task
async function deleteTask(id) {
    await fetch(`${API_BASE}/tasks/${id}`, {
        method: "DELETE",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    fetchTasks();
}

// logout
function logout() {
    localStorage.removeItem("access_token");
    window.location.href = "login.html";
}