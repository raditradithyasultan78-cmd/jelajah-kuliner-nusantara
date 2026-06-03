const toggle = document.getElementById("darkModeToggle");

toggle.addEventListener("click", () => {

    document.body.classList.toggle("dark-mode");

    if(document.body.classList.contains("dark-mode")){
        toggle.textContent = "☀️";
    }
    else{
        toggle.textContent = "🌙";
    }

});

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

menuToggle.addEventListener("click", () => {
    navLinks.classList.toggle("active");
});