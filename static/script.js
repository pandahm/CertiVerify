document.addEventListener("DOMContentLoaded", function () {

    // Certificate search
    const searchInput = document.getElementById("searchInput");
    const table = document.getElementById("certificateTable");

    if (searchInput && table) {
        searchInput.addEventListener("input", function () {
            const searchValue = this.value.toLowerCase();
            const rows = table.querySelectorAll("tbody tr");

            rows.forEach(function (row) {
                const rowText = row.innerText.toLowerCase();

                row.style.display = rowText.includes(searchValue)
                    ? ""
                    : "none";
            });
        });
    }

    // Confirm before generating a certificate
    const certificateForm = document.querySelector(
        'form[action="/add"]'
    );

    if (certificateForm) {
        certificateForm.addEventListener("submit", function (event) {
            const confirmed = confirm(
                "Are you sure you want to generate this certificate?"
            );

            if (!confirmed) {
                event.preventDefault();
            }
        });
    }

});