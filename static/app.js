function getToken() {
    return localStorage.getItem("token");
}

function logout() {
    alert("Logout clicked");

    localStorage.removeItem("token");

    window.location.href = "/login-page";
}