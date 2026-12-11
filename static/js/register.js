document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('register-form');
    const message = document.getElementById('register-message');

    form.addEventListener('submit', function (event) {
        event.preventDefault();
        const formData = new FormData(form);

        fetch('/api/registration/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: formData.get('username'),
                email: formData.get('email'),
                password: formData.get('password')
            })
        })
            .then(function (response) {
                return response.json().then(function (body) {
                    if (!response.ok) {
                        throw new Error(JSON.stringify(body));
                    }
                    return body;
                });
            })
            .then(function (body) {
                localStorage.setItem('token', body.token);
                localStorage.setItem('username', body.user.username);
                message.className = 'notice success';
                message.textContent = 'Registration successful. Redirecting to bookings...';
                window.location.href = '/bookings/';
            })
            .catch(function (error) {
                message.className = 'notice error';
                message.textContent = 'Registration failed: ' + error.message;
            });
    });
});
