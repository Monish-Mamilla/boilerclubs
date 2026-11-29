
// Store favorites in the browser so users do not need an account.
let favorites = JSON.parse(
    localStorage.getItem("favorites") || "[]"
);

let showingFavorites = false;

const favoriteButtons = document.querySelectorAll(".favorite-btn");
const clubItems = document.querySelectorAll(".club-item");
const showFavoritesButton = document.getElementById("show-favorites");


function updateButtons() {
    favoriteButtons.forEach(button => {
        const id = button.dataset.id;
        const saved = favorites.includes(id);

        button.textContent = saved ? "★ Saved" : "☆ Save Club";
        button.classList.toggle("saved", saved);
    });
}


function updateClubVisibility() {
    clubItems.forEach(club => {
        const id = club.dataset.clubId;

        club.hidden = showingFavorites && !favorites.includes(id);
    });
}


favoriteButtons.forEach(button => {
    button.addEventListener("click", () => {
        const id = button.dataset.id;

        if (favorites.includes(id)) {
            favorites = favorites.filter(item => item !== id);
        } else {
            favorites.push(id);
        }

        // Save changes so favorites survive page refreshes.
        localStorage.setItem("favorites", JSON.stringify(favorites));

        updateButtons();
        updateClubVisibility();
    });
});


showFavoritesButton.addEventListener("click", () => {
    showingFavorites = !showingFavorites;

    showFavoritesButton.textContent = showingFavorites
        ? "Show All Clubs"
        : "Show Favorites";

    updateClubVisibility();
});


updateButtons();
