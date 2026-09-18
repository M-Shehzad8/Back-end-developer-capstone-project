document.addEventListener('DOMContentLoaded', function() {
    fetch('/api/bookings/')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('bookings');
            data.forEach(booking => {
                const div = document.createElement('div');
                div.className = 'booking';
                div.textContent = 'Table ' + booking.table_number + ' - $' + booking.total_amount;
                container.appendChild(div);
            });
        });
});