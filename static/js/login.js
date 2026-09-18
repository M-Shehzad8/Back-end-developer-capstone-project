document.getElementById('login-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    fetch('/api/registration/login/', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            username: formData.get('username'),
            password: formData.get('password')
        })
    }).then(response => response.json())
      .then(data => alert('Login successful'))
      .catch(err => alert('Login failed'));
});