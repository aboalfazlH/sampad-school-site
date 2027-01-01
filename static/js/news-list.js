const filterButtons = [...document.querySelectorAll(".filter-chip")];
const cards = [...document.querySelectorAll(".news-card")];
const searchInput = document.getElementById("newsSearch");
const emptyState = document.getElementById("emptyState");
const resetButton = document.getElementById("resetFilters");
const loadMoreButton = document.getElementById("loadMore");
let activeCategory = "all";
let visibleLimit = 6;

function normalizeText(value) {
    return (value || "").toString().trim().toLocaleLowerCase("fa")
        .replace(/[ي]/g, "ی").replace(/[ك]/g, "ک");
}

function updateNews() {
    const query = normalizeText(searchInput.value);
    let shown = 0;

    cards.forEach((card) => {
        const categoryMatch = activeCategory === "all" || card.dataset.category === activeCategory;
        const searchable = normalizeText(card.dataset.title + " " + card.innerText);
        const searchMatch = !query || searchable.includes(query);
        const shouldShow = categoryMatch && searchMatch && shown < visibleLimit;
        card.hidden = !shouldShow;
        if (categoryMatch && searchMatch) shown++;
    });

    const matchingCount = cards.filter(card => {
        const categoryMatch = activeCategory === "all" || card.dataset.category === activeCategory;
        const searchable = normalizeText(card.dataset.title + " " + card.innerText);
        return categoryMatch && (!query || searchable.includes(query));
    }).length;

    emptyState.hidden = matchingCount !== 0;
    loadMoreButton.hidden = matchingCount <= visibleLimit;
}

filterButtons.forEach(button => {
    button.addEventListener("click", () => {
        filterButtons.forEach(item => item.classList.remove("active"));
        button.classList.add("active");
        activeCategory = button.dataset.category;
        visibleLimit = 6;
        updateNews();
    });
});

searchInput.addEventListener("input", () => {
    visibleLimit = 6;
    updateNews();
});

loadMoreButton.addEventListener("click", () => {
    visibleLimit += 6;
    updateNews();
});

resetButton.addEventListener("click", () => {
    activeCategory = "all";
    searchInput.value = "";
    visibleLimit = 6;
    filterButtons.forEach(button => button.classList.toggle("active", button.dataset.category === "all"));
    updateNews();
});

cards.forEach((card, index) => {
    const readButton = card.querySelector("[data-read]");
    readButton.addEventListener("click", () => {
        window.location.href = `NewsDetail.html?id=${index + 1}`;
    });
});

updateNews();