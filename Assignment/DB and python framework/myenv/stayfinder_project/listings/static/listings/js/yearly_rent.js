document.addEventListener('DOMContentLoaded', function () {

    let button = document.getElementById('yearlyBtn');

    button.addEventListener('click', function () {

        let rent = Number(button.dataset.rent);

        let yearlyRent = rent * 12;

        document.getElementById('result').innerText =
            "Yearly Rent: ₹" + yearlyRent;

    });

});