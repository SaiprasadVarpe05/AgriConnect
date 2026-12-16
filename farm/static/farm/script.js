document.addEventListener("DOMContentLoaded", function () {
    // Confirm before deleting any crop, transaction, or listing
    const deleteButtons = document.querySelectorAll(".btn-danger");
    deleteButtons.forEach(function (btn) {
        btn.addEventListener("click", function (event) {
            if (!confirm("Are you sure you want to delete this item?")) {
                event.preventDefault();
            }
        });
    });
});
