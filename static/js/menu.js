document.addEventListener('DOMContentLoaded', function () {
    const container = document.getElementById('menu-items');

    fetch('/api/menu-items/')
        .then(function (response) {
            if (!response.ok) {
                throw new Error('Request failed with status ' + response.status);
            }
            return response.json();
        })
        .then(function (items) {
            container.innerHTML = '';
            if (!items.length) {
                container.innerHTML = '<p class="muted">The menu is empty.</p>';
                return;
            }
            items.forEach(function (item) {
                const div = document.createElement('div');
                div.className = 'item';
                const description = item.description ? ' &ndash; ' + item.description : '';
                const category = item.category ? ' [' + item.category + ']' : '';
                div.innerHTML =
                    '<strong>' + item.name + '</strong>' + category +
                    ' &middot; $' + Number(item.price).toFixed(2) + description;
                container.appendChild(div);
            });
        })
        .catch(function (error) {
            container.innerHTML = '<p class="muted">Could not load the menu: ' + error.message + '</p>';
        });
});
