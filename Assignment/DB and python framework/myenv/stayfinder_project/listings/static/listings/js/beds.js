document.addEventListener('DOMContentLoaded', function () {
    const message = document.getElementById('msg');
    const csrfInput = document.querySelector('#csrf-form input[name="csrfmiddlewaretoken"]');
    let hideTimer;

    function showMessage(text, success) {
        message.textContent = text;
        message.style.color = success ? 'green' : 'red';
        if (hideTimer) window.clearTimeout(hideTimer);
        hideTimer = window.setTimeout(function () {
            message.textContent = '';
        }, 3000);
    }

    document.querySelectorAll('.save-beds').forEach(function (button) {
        button.addEventListener('click', async function () {
            const row = button.closest('tr');
            const input = row.querySelector('.beds-input');
            const beds = Number(input.value);
            try {
                const response = await fetch(button.dataset.url, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': csrfInput ? csrfInput.value : ''
                    },
                    body: JSON.stringify({ available_beds: beds })
                });
                let data;
                try {
                    data = await response.json();
                } catch (error) {
                    throw new Error('The server returned an invalid response.');
                }
                if (!response.ok) {
                    throw new Error(data.error || 'Unable to update available beds.');
                }
                row.querySelector('.beds-value').textContent = data.available_beds;
                showMessage('Beds updated for ' + data.name, true);
            } catch (error) {
                showMessage(error.message || 'Unable to update available beds.', false);
            }
        });
    });
});
