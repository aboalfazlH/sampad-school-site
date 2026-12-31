const menuToggle = document.getElementById("menuToggle");
const navbar = document.getElementById("navbar");



menuToggle.addEventListener("click", () => {
    const isOpen = navbar.classList.toggle("show");

    menuToggle.setAttribute("aria-expanded", String(isOpen));
    menuToggle.setAttribute(
        "aria-label",
        isOpen ? "بستن منو" : "باز کردن منو"
    );
});

document.querySelectorAll(".navbar a").forEach((link) => {
    link.addEventListener("click", () => {
        navbar.classList.remove("show");
        menuToggle.setAttribute("aria-expanded", "false");
    });
});

const refreshCaptcha = document.getElementById("refreshCaptcha");

if (refreshCaptcha) {
    refreshCaptcha.addEventListener("click", async () => {
        try {
            const response = await fetch(
                refreshCaptcha.dataset.refreshUrl,
                {
                    method: "GET",
                    headers: {
                        "X-Requested-With": "XMLHttpRequest"
                    }
                }
            );

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}`);
            }

            const data = await response.json();

            const image = document.querySelector("img.captcha");
            const keyInput = document.querySelector(
                'input[name="captcha_0"]'
            );
            const answerInput = document.querySelector(
                'input[name="captcha_1"]'
            );

            if (!image || !keyInput || !answerInput) {
                throw new Error("Captcha elements not found");
            }

            image.src = data.image_url;
            keyInput.value = data.key;
            answerInput.value = "";

        } catch (error) {
            console.error("Captcha refresh error:", error);
        }
    });
}