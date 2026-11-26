
// Get HTML elements
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");
const button = document.querySelector("button");

// Create character counter
const counter = document.createElement("p");
counter.classList.add("character-count");
counter.textContent = "Characters: 0";

textarea.insertAdjacentElement("afterend", counter);

// Update character count
textarea.addEventListener("input", function () {
    const text = textarea.value;

    counter.textContent = `Characters: ${text.length}`;
});

// Form submission
form.addEventListener("submit", function (event) {

    const news = textarea.value.trim();

    // Prevent empty input
    if (news.length === 0) {
        event.preventDefault();

        alert("Please enter some news!");
        return;
    }

    // Loading state
    button.textContent = "Analyzing...";
    button.disabled = true;

});

// Show prediction result smoothly
const result = document.querySelector(".result");

if (result) {
    result.style.opacity = "0";

    setTimeout(function () {
        result.style.transition = "opacity 0.5s ease";
        result.style.opacity = "1";
    }, 100);
}
