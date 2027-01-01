const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
document.getElementById("shareButton").addEventListener("click", async() => {
    const shareDataElement = $("#share-data")
    let shareDataDjango = {};
    
    if (shareDataElement) {
        try {
            shareDataDjango = JSON.parse(shareDataElement.textContent);
        } catch (error) {
            console.error("خطا در خواندن اطلاعات:", error);
        }
    }
    const shareData = { title: shareDataDjango.title, text: shareDataDjango.text, url: window.location.href };
    try {
        if (navigator.share) await navigator.share(shareData);
        else if (navigator.clipboard) {
            await navigator.clipboard.writeText(window.location.href);
            showToast("پیوند خبر کپی شد.");
        } else {
            showToast("امکان اشتراک‌گذاری در این مرورگر وجود ندارد.");
        }
    } catch (error) {
        if (error.name !== "AbortError") showToast("اشتراک‌گذاری انجام نشد.");
    }
});

function showToast(message) {
    const toast = document.getElementById("toast");
    toast.textContent = message;
    toast.classList.add("show");
    setTimeout(() => toast.classList.remove("show"), 2400);
}