// Runs after the page loads
document.addEventListener("DOMContentLoaded", function () {
  // Mobile menu toggle
  const toggle = document.getElementById("menuToggle");
  const links = document.getElementById("navLinks");
  if (toggle && links) {
    toggle.addEventListener("click", function () { links.classList.toggle("open"); });
  }

  // Interactive "Say Hello" button on the home page
  const greetBtn = document.getElementById("greetBtn");
  const greetText = document.getElementById("greetText");
  if (greetBtn && greetText) {
    const greetings = ["Hello there! 👋", "Welcome to Flask! 🐍", "Have a great day! ☀️", "Happy coding! 💻"];
    let i = 0;
    greetBtn.addEventListener("click", function () {
      greetText.textContent = greetings[i % greetings.length];
      i++;
    });
  }

  // Contact form validation
  const form = document.getElementById("contactForm");
  if (!form) return;

  function setError(field, errorId, text) {
    document.getElementById(errorId).textContent = text;
    field.classList.toggle("invalid", text !== "");
  }

  form.addEventListener("submit", function (event) {
    const name = form.name, email = form.email, message = form.message;
    let valid = true;
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (name.value.trim().length < 2) { setError(name, "nameError", "Please enter at least 2 characters."); valid = false; }
    else setError(name, "nameError", "");

    if (!emailPattern.test(email.value.trim())) { setError(email, "emailError", "Please enter a valid email address."); valid = false; }
    else setError(email, "emailError", "");

    if (message.value.trim().length < 10) { setError(message, "messageError", "Message must be at least 10 characters."); valid = false; }
    else setError(message, "messageError", "");

    if (!valid) { event.preventDefault(); return; }

    const box = document.getElementById("jsMessage");
    box.textContent = "Looks good! Sending your message...";
    box.classList.remove("hidden");
  });
});
