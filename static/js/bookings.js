document.addEventListener('DOMContentLoaded', function () {
    const token = localStorage.getItem('token');
    const authStatus = document.getElementById('auth-status');
    const form = document.getElementById('booking-form');
    const container = document.getElementById('bookings');

    if (token) {
        authStatus.className = 'notice success';
        authStatus.textContent = 'You are signed in. New bookings will be linked to your account.';
    } else {
        authStatus.className = 'notice info';
        authStatus.innerHTML = 'You are browsing as a guest. <a href="/login/">Log in</a> to create or manage bookings.';
    }

    function flatten(data) {
        return Array.isArray(data) ? data : (data.results || []);
    }

    function loadBookings() {
        fetch('/api/bookings/')
            .then(function (response) {
                if (!response.ok) {
                    throw new Error('Request failed with status ' + response.status);
                }
                return response.json();
            })
            .then(function (data) {
                const bookings = flatten(data);
                container.innerHTML = '';
                if (!bookings.length) {
                    container.innerHTML = '<p class="muted">No bookings yet.</p>';
                    return;
                }
                bookings.forEach(function (booking) {
                    const div = document.createElement('div');
                    div.className = 'booking';
                    div.innerHTML =
                        '<strong>Table ' + booking.table_number + '</strong>' +
                        ' &middot; ' + booking.no_of_guests + ' guest(s)' +
                        ' &middot; ' + new Date(booking.booking_date).toLocaleString() +
                        ' &middot; $' + Number(booking.total_amount).toFixed(2) +
                        '<br><span class="muted">Booked by ' + booking.customer + '</span>';
                    container.appendChild(div);
                });
            })
            .catch(function (error) {
                container.innerHTML = '<p class="muted">Could not load bookings: ' + error.message + '</p>';
            });
    }

    form.addEventListener('submit', function (event) {
        event.preventDefault();
        if (!token) {
            authStatus.className = 'notice error';
            authStatus.innerHTML = 'Please <a href="/login/">log in</a> before booking a table.';
            return;
        }
        const formData = new FormData(form);
        fetch('/api/bookings/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': 'Token ' + token
            },
            body: JSON.stringify({
                table_number: Number(formData.get('table_number')),
                no_of_guests: Number(formData.get('no_of_guests')),
                booking_date: formData.get('booking_date'),
                total_amount: formData.get('total_amount')
            })
        })
            .then(function (response) {
                return response.json().then(function (body) {
                    if (!response.ok) {
                        throw new Error(body.detail || JSON.stringify(body));
                    }
                    return body;
                });
            })
            .then(function () {
                form.reset();
                loadBookings();
            })
            .catch(function (error) {
                authStatus.className = 'notice error';
                authStatus.textContent = 'Booking failed: ' + error.message;
            });
    });

    loadBookings();
});
