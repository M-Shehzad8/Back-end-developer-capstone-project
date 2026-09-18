document.addEventListener('DOMContentLoaded', function() {
    fetch('/api/menu-items/')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('menu-items');
            data.forEach(item => {
                const div = document.createElement('div');
                div.className = 'item';
                div.textContent = item.name + ' - $' + item.price;
                container.appendChild(div);
            });
        });
});