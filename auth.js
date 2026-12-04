// Function to handle user signup
function signup(event) {
    event.preventDefault(); // Prevent form refresh

    const email = document.getElementById("signup-email").value;
    const password = document.getElementById("signup-password").value;

    if (localStorage.getItem(email)) {
        alert("Email already registered! Please login.");
        return;
    }

    localStorage.setItem(email, JSON.stringify({ password }));
    alert("Signup successful! Please login.");
    window.location.href = "login.html";
}

// Function to handle user login
function login(event) {
    event.preventDefault(); // Prevent form refresh

    const email = document.getElementById("login-email").value;
    const password = document.getElementById("login-password").value;

    const storedUser = JSON.parse(localStorage.getItem(email));

    if (!storedUser || storedUser.password !== password) {
        alert("Invalid email or password!");
        return;
    }

    localStorage.setItem("loggedInUser", email);
    alert("Login successful!");
    window.location.href = "index.html"; // Redirect to home
}

// Function to check if user is logged in and toggle buttons
function checkAuth() {
    const user = localStorage.getItem("loggedInUser");

    if (user) {
        document.getElementById("login-btn").style.display = "none";
        document.getElementById("signup-btn").style.display = "none";
        document.getElementById("logout-btn").style.display = "inline-block";
    } else {
        document.getElementById("login-btn").style.display = "inline-block";
        document.getElementById("signup-btn").style.display = "inline-block";
        document.getElementById("logout-btn").style.display = "none";
    }
}

// Function to log out the user
function logout() {
    localStorage.removeItem("loggedInUser");
    alert("Logged out successfully!");
    window.location.href = "login.html"; // Redirect to login after logout
}

// Run authentication check on all pages
document.addEventListener("DOMContentLoaded", checkAuth);
