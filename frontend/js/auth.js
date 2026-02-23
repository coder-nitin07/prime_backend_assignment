const API_BASE = "http://127.0.0.1:8000/api/v1";

const registerForm = document.getElementById("registerForm");
const loginForm = document.getElementById("loginForm");
const message = document.getElementById("message");

// REGISTER
if (registerForm) {
    registerForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;

        const response = await fetch(`${API_BASE}/auth/register`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            message.style.color = "green";
            message.textContent = "Registration successful! Redirecting...";
            setTimeout(() => window.location.href = "login.html", 1500);
        } else {
            message.style.color = "red";
            message.textContent = data.error?.message || "Registration failed";
        }
    });
}

// LOGIN
if (loginForm) {
    loginForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;

        const response = await fetch(`${API_BASE}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            // Save JWT
            localStorage.setItem("access_token", data.access_token);

            message.style.color = "green";
            message.textContent = "Login successful! Redirecting...";

            setTimeout(() => window.location.href = "dashboard.html", 1500);
        } else {
            message.style.color = "red";
            message.textContent = data.error?.message || "Invalid credentials";
        }
    });
}