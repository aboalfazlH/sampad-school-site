const menuToggle = document.getElementById("menuToggle");
const navbar = document.getElementById("navbar");

// باز و بسته کردن منوی موبایل
menuToggle.addEventListener("click", () => {
    const isOpen = navbar.classList.toggle("show");

    menuToggle.setAttribute("aria-expanded", String(isOpen));
    menuToggle.setAttribute(
        "aria-label",
        isOpen ? "بستن منو" : "باز کردن منو"
    );
});

// بستن منو بعد از انتخاب هر لینک
document.querySelectorAll(".navbar a").forEach((link) => {
    link.addEventListener("click", () => {
        navbar.classList.remove("show");
        menuToggle.setAttribute("aria-expanded", "false");
    });
});

// فرم ارتباط با مدرسه
const contactForm = document.getElementById("contactForm");
const formMessage = document.getElementById("formMessage");

contactForm.addEventListener("submit", (event) => {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const message = document.getElementById("message").value.trim();

    if (!name || !phone || !message) {
        formMessage.textContent = "لطفاً همه فیلدهای ضروری را تکمیل کنید.";
        return;
    }

    formMessage.textContent =
        "فرم شما در نسخه نمایشی ثبت نشد؛ برای ارسال واقعی باید به بک‌اند متصل شود.";

    contactForm.reset();
});