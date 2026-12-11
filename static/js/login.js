document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('login-form');
    const message = document.getElementById('login-message');

    form.addEventListener('submit', function (event) {
        event.preventDefault();
        const formData = new FormData(form);

        fetch('/api/registration/login/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: formData.get('username'),
                password: formData.get('password')
            })
        })
            .then(function (response) {
                return response.json().then(function (body) {
                    if (!response.ok) {
                        throw new Error(body.detail || 'Invalid username or password.');
                    }
                    return body;
                });
            })
            .then(function (body) {
                localStorage.setItem('token', body.token);
                localStorage.setItem('username', body.user.username);
                message.className = 'notice success';
                message.textContent = 'Login successful. Redirecting to bookings...';
                window.location.href = '/bookings/';
            })
            .catch(function (error) {
                message.className = 'notice error';
                message.textContent = 'Login failed: ' + error.message;
            });
    });
});
