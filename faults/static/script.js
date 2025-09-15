// Run when page is loaded
document.addEventListener("DOMContentLoaded", () => {
    // ================== IMAGE MODAL ==================
    const modal = document.getElementById("imgModal");
    const modalImg = document.getElementById("modalImg");
    const closeBtn = document.getElementsByClassName("close")[0];

    // Open modal on image click
    document.querySelectorAll(".zoomable").forEach(img => {
        img.addEventListener("click", function () {
            modal.style.display = "flex";
            modalImg.src = this.src;
        });
    });

    // Close modal on X
    closeBtn.addEventListener("click", () => {
        modal.style.display = "none";
    });

    // Close modal on outside click
    modal.addEventListener("click", (e) => {
        if (e.target === modal) modal.style.display = "none";
    });

    // ================== SEARCH + FILTER ==================
    const searchBox = document.getElementById("searchBox");
    const statusFilter = document.getElementById("statusFilter");
    const cards = document.querySelectorAll(".card");

    function filterCards() {
        const searchValue = searchBox.value.toLowerCase();
        const statusValue = statusFilter.value;

        cards.forEach(card => {
            const faultId = card.dataset.id.toLowerCase();
            const faultTime = card.dataset.time.toLowerCase();
            const faultStatus = card.dataset.status.toLowerCase();

            // Check conditions
            const matchesSearch = faultId.includes(searchValue) || faultTime.includes(searchValue);
            const matchesStatus = !statusValue || faultStatus === statusValue;

            if (matchesSearch && matchesStatus) {
                card.style.display = "block";
            } else {
                card.style.display = "none";
            }
        });
    }

    // Event listeners
    searchBox.addEventListener("input", filterCards);
    statusFilter.addEventListener("change", filterCards);
});
