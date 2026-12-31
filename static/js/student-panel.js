const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

const pageContent = $("#pageContent");
const pageHeading = $("#pageHeading");
const toastEl = $("#toast");

let toastTimer;

const studentDataElement = $("#student-dashboard-data");

let studentData = {};

if (studentDataElement) {
    try {
        studentData = JSON.parse(studentDataElement.textContent);
    } catch (error) {
        console.error("خطا در خواندن اطلاعات دانش‌آموز:", error);
    }
}

const studentName = studentData.name || "دانش‌آموز";
const studentInitial = studentData.initial || studentName.charAt(0) || "؟";
const studentGrade = studentData.grade || "پایه تحصیلی نامشخص";
const studentClassroom = studentData.classroom || "کلاس تعیین نشده";
const studentNumber = studentData.student_number || "ثبت نشده";

const studentClassLabel = `${studentGrade} · کلاس ${studentClassroom}`;

function toast(message) {
    if (!toastEl) return;

    toastEl.textContent = message;
    toastEl.classList.add("show");

    clearTimeout(toastTimer);

    toastTimer = setTimeout(() => {
        toastEl.classList.remove("show");
    }, 2600);
}

const notices = [
    ["ثبت‌نام مسابقه علمی هفته آغاز شد", "امروز · باشگاه خلاقیت"],
    ["برنامه کلاس‌های هفته آینده منتشر شد", "دیروز · آموزش"],
    ["جزوه فصل دوم علوم به محتوای شما اضافه شد", "۲ روز پیش · محتوای آموزشی"]
];

const courses = [
    {
        type: "course",
        icon: "▶",
        title: "دوره جمع‌بندی ریاضی هشتم",
        desc: "ویدیوهای آموزشی و تمرین‌های تکمیلی فصل‌های کتاب",
        meta: "۱۲ جلسه · ۶ ساعت",
        tag: "دوره"
    },
    {
        type: "course",
        icon: "▶",
        title: "آموزش مقدماتی برنامه‌نویسی",
        desc: "آشنایی با منطق برنامه‌نویسی و حل مسئله",
        meta: "۸ جلسه · ۴ ساعت",
        tag: "دوره"
    },
    {
        type: "pdf",
        icon: "▤",
        title: "جزوه فصل دوم علوم",
        desc: "خلاصه نکات مهم به همراه پرسش‌های تشریحی",
        meta: "PDF · ۱۸ صفحه",
        tag: "جزوه"
    },
    {
        type: "pdf",
        icon: "▤",
        title: "نمونه سؤال ریاضی نوبت اول",
        desc: "مجموعه پرسش‌های تمرینی برای آمادگی امتحان",
        meta: "PDF · ۶ صفحه",
        tag: "نمونه‌سؤال"
    },
    {
        type: "exam",
        icon: "✎",
        title: "آزمون آنلاین علوم",
        desc: "آزمون تمرینی از مباحث تدریس‌شده علوم هشتم",
        meta: "۲۰ سؤال · ۲۵ دقیقه",
        tag: "آزمون"
    }
];

const news = [
    {
        title: "آغاز ثبت‌نام مسابقات علمی مدرسه",
        date: "۱۴۰۵/۰۹/۱۲",
        category: "مسابقات",
        desc: "دانش‌آموزان علاقه‌مند می‌توانند برای شرکت در رقابت‌های علمی ثبت‌نام کنند."
    },
    {
        title: "انتشار برنامه امتحانات میان‌ترم",
        date: "۱۴۰۵/۰۹/۱۰",
        category: "آموزشی",
        desc: "برنامه امتحانات میان‌ترم در پنل دانش‌آموزان قرار گرفت. برای مشاهده جزئیات وارد بخش امتحانات شوید."
    },
    {
        title: "جشنواره خلاقیت و ایده‌های دانش‌آموزی",
        date: "۱۴۰۵/۰۹/۰۷",
        category: "فرهنگی",
        desc: "ایده‌ها و دستاوردهای خلاقانه خود را برای حضور در جشنواره آماده کنید."
    }
];

const subjects = [
    ["ریاضی", 19.25],
    ["علوم", 18.5],
    ["فارسی", 19],
    ["زبان انگلیسی", 17.75],
    ["عربی", 18],
    ["مطالعات اجتماعی", 19.5]
];

const pageTitles = {
    dashboard: "داشبورد",
    content: "دوره‌ها و محتوای من",
    timetable: "برنامه کلاسی",
    exams: "برنامه امتحانات",
    grades: "نمرات و پیشرفت تحصیلی",
    club: "باشگاه خلاقیت",
    news: "اخبار و اطلاعیه‌ها",
    counseling: "ارتباط با مشاور",
    settings: "تنظیمات حساب"
};

function go(page) {
    if (!pageTitles[page]) return;

    pageHeading.textContent = pageTitles[page];

    $$(".nav-link").forEach(button => {
        button.classList.toggle("active", button.dataset.page === page);
    });

    render(page);
    closeMenu();

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}

function closeMenu() {
    $("#sidebar")?.classList.remove("open");
    $("#sidebarBackdrop")?.classList.remove("show");
}

$$(".nav-link").forEach(button => {
    button.addEventListener("click", () => {
        go(button.dataset.page);
    });
});

$("#menuToggle")?.addEventListener("click", () => {
    $("#sidebar")?.classList.add("open");
    $("#sidebarBackdrop")?.classList.add("show");
});

$("#closeSidebar")?.addEventListener("click", closeMenu);
$("#sidebarBackdrop")?.addEventListener("click", closeMenu);

$("#notificationBtn")?.addEventListener("click", () => {
    toast("۳ اعلان جدید یا خوانده‌نشده در بخش اطلاعیه‌ها");
});

const logoutForm = $("#logoutForm");

if (logoutForm) {
    logoutForm.addEventListener("submit", event => {
        if (!confirm("آیا مطمئن هستید که می‌خواهید از حساب خارج شوید؟")) {
            event.preventDefault();
        }
    });
}

function render(page) {
    const views = {
        dashboard: dashboardView,
        content: contentView,
        timetable: timetableView,
        exams: examsView,
        grades: gradesView,
        club: clubView,
        news: newsView,
        counseling: counselingView,
        settings: settingsView
    };

    if (!views[page] || !pageContent) return;

    pageContent.innerHTML = views[page]();

    if (page === "content") bindContent();
    if (page === "club") bindQuiz();
    if (page === "news") bindNews();
    if (page === "counseling") bindChat();
    if (page === "settings") bindSettings();
    if (page === "grades") bindGrades();
}

function dashboardView() {
    return `
    <section class="welcome">
        <div>
            <h2>سلام ${studentName}، به پنل دانش‌آموزی خوش آمدی 👋</h2>
            <p>
                هر روز یک قدم به هدف‌هایت نزدیک‌تر شو.
                مسیر پیشرفتت را از همین‌جا دنبال کن.
            </p>
        </div>

        <div class="welcome-badge">
            ${studentClassLabel}
        </div>
    </section>

    <div class="stats-grid">
        <article class="stat-card">
            <div class="stat-icon">▤</div>
            <div>
                <small>محتوای آموزشی من</small>
                <strong>۵</strong>
                <em>مورد قابل استفاده</em>
            </div>
        </article>

        <article class="stat-card">
            <div class="stat-icon">◈</div>
            <div>
                <small>معدل کل</small>
                <strong>۱۸.۶۷</strong>
                <em>عملکرد خوب</em>
            </div>
        </article>

        <article class="stat-card">
            <div class="stat-icon">▣</div>
            <div>
                <small>امتحان پیش‌رو</small>
                <strong>۲</strong>
                <em>در هفته آینده</em>
            </div>
        </article>

        <article class="stat-card">
            <div class="stat-icon">✦</div>
            <div>
                <small>امتیاز باشگاه</small>
                <strong id="dashboardPoints">${getPoints()}</strong>
                <em>امتیاز کسب‌شده</em>
            </div>
        </article>
    </div>

    <div class="dashboard-grid">
        <div>
            <section class="panel">
                <div class="panel-head">
                    <h3>وضعیت درسی</h3>
                    <button data-go="grades">مشاهده کارنامه ←</button>
                </div>

                ${[
                    ["ریاضی", 92],
                    ["علوم", 86],
                    ["فارسی", 90],
                    ["زبان انگلیسی", 78]
                ].map(([name, value]) => `
                    <div class="progress-row">
                        <span>${name}</span>
                        <b>${value}٪</b>
                    </div>
                    <div class="progress-line">
                        <span style="width:${value}%"></span>
                    </div>
                `).join("")}
            </section>

            <section class="panel">
                <div class="panel-head">
                    <h3>امتحانات نزدیک</h3>
                    <button data-go="exams">همه امتحانات ←</button>
                </div>

                <div class="notice-item">
                    <span class="notice-dot"></span>
                    <div>
                        <strong>آزمون ریاضی · فصل سوم</strong>
                        <small>شنبه ۱۸ آذر · ساعت ۸:۰۰</small>
                    </div>
                </div>

                <div class="notice-item">
                    <span class="notice-dot"></span>
                    <div>
                        <strong>آزمون علوم · فصل دوم</strong>
                        <small>دوشنبه ۲۰ آذر · ساعت ۱۰:۰۰</small>
                    </div>
                </div>
            </section>
        </div>

        <div>
            <section class="panel">
                <div class="panel-head">
                    <h3>اطلاعیه‌های اخیر</h3>
                    <button data-go="news">مشاهده همه ←</button>
                </div>

                ${notices.map(notice => `
                    <div class="notice-item">
                        <span class="notice-dot"></span>
                        <div>
                            <strong>${notice[0]}</strong>
                            <small>${notice[1]}</small>
                        </div>
                    </div>
                `).join("")}
            </section>

            <section class="panel">
                <div class="panel-head">
                    <h3>دسترسی سریع</h3>
                </div>

                <div class="quick-actions">
                    <button class="secondary-btn" data-go="content">محتوای آموزشی</button>
                    <button class="secondary-btn" data-go="timetable">برنامه کلاسی</button>
                    <button class="secondary-btn" data-go="club">مسابقه اطلاعات عمومی</button>
                    <button class="secondary-btn" data-go="counseling">گفت‌وگو با مشاور</button>
                </div>
            </section>
        </div>
    </div>`;
}

pageContent?.addEventListener("click", event => {
    const button = event.target.closest("[data-go]");

    if (button) {
        go(button.dataset.go);
    }
});

const enhancedItems = [
    {
        type: "course",
        icon: "▶",
        title: "دوره جمع‌بندی ریاضی هشتم",
        desc: "آموزش ویدیویی فصل‌ها به همراه تمرین و مرور نکات مهم",
        meta: "۱۲ جلسه · ۶ ساعت",
        tag: "دوره"
    },
    {
        type: "course",
        icon: "▶",
        title: "آموزش مقدماتی برنامه‌نویسی",
        desc: "آشنایی با منطق برنامه‌نویسی و حل مسئله",
        meta: "۸ جلسه · ۴ ساعت",
        tag: "دوره"
    },
    {
        type: "pdf",
        icon: "▤",
        title: "جزوه فصل دوم علوم",
        desc: "خلاصه نکات مهم به همراه پرسش‌های تشریحی",
        meta: "PDF · ۱۸ صفحه",
        tag: "جزوه"
    },
    {
        type: "sample",
        icon: "▧",
        title: "نمونه سؤال ریاضی نوبت اول",
        desc: "مجموعه پرسش‌های تمرینی برای آمادگی امتحان",
        meta: "PDF · ۶ صفحه",
        tag: "نمونه‌سؤال"
    },
    {
        type: "exam",
        icon: "✎",
        title: "آزمون آنلاین علوم",
        desc: "آزمون تمرینی از مباحث تدریس‌شده علوم هشتم",
        meta: "آزمون تمرینی · چهارگزینه‌ای",
        tag: "آزمون"
    }
];

function walletMarkup() {
    return `
        <div class="wallet-chip">
            <span class="wallet-coin">●</span>
            <span>
                <small>کیف پول امتیازها</small>
                <strong id="walletCoins">${getPoints()} سکه</strong>
            </span>
        </div>
    `;
}

function enhancedCards(items = enhancedItems) {
    return items.map(item => `
        <article class="content-card">
            <div class="card-cover">${item.icon}</div>

            <div class="card-body">
                <h3>${item.title}</h3>
                <p>${item.desc}</p>

                <div class="card-meta">
                    <span>${item.meta}</span>
                    <span class="badge">${item.tag}</span>
                </div>

                <button
                    class="primary-btn"
                    data-open-content="${enhancedItems.indexOf(item)}"
                >
                    ${
                        item.type === "course"
                            ? "مشاهده دوره"
                            : item.type === "pdf"
                                ? "مشاهده جزوه"
                                : item.type === "sample"
                                    ? "مشاهده نمونه‌سؤال"
                                    : "شروع آزمون"
                    }
                </button>
            </div>
        </article>
    `).join("");
}

function contentView() {
    return `
        <div class="section-title">
            <div>
                <h2>دوره‌ها و محتوای خریداری‌شده من</h2>
                <p>به محتوایی که تهیه کرده‌ای دسترسی داشته باش و یادگیری را ادامه بده.</p>
            </div>
        </div>

        <div class="wallet-note">
            تمام دوره‌ها، جزوه‌ها، نمونه‌سؤال‌ها و آزمون‌های فعال تو در این بخش قرار دارند.
        </div>

        <div class="toolbar">
            <input
                class="search-box"
                id="contentSearch"
                placeholder="جست‌وجو در محتوای من..."
            >
        </div>

        <div class="tabs" id="contentTabs">
            <button class="tab-btn active" data-filter="all">همه محتوا</button>
            <button class="tab-btn" data-filter="course">دوره‌ها</button>
            <button class="tab-btn" data-filter="pdf">جزوه‌ها</button>
            <button class="tab-btn" data-filter="sample">نمونه‌سؤال‌ها</button>
            <button class="tab-btn" data-filter="exam">آزمون‌های آنلاین</button>
        </div>

        <div class="cards-grid" id="contentGrid">
            ${enhancedCards()}
        </div>
    `;
}

function bindContent() {
    let filter = "all";

    const searchInput = $("#contentSearch");
    const contentTabs = $("#contentTabs");
    const contentGrid = $("#contentGrid");

    if (!searchInput || !contentTabs || !contentGrid) return;

    const update = () => {
        const query = searchInput.value.trim();

        const filteredItems = enhancedItems.filter(item => {
            const matchesFilter =
                filter === "all" || item.type === filter;

            const matchesSearch =
                !query ||
                (item.title + item.desc).includes(query);

            return matchesFilter && matchesSearch;
        });

        contentGrid.innerHTML = filteredItems.length
            ? enhancedCards(filteredItems)
            : "<p>محتوایی با این عبارت پیدا نشد.</p>";
    };

    contentTabs.addEventListener("click", event => {
        const button = event.target.closest("button[data-filter]");

        if (!button) return;

        filter = button.dataset.filter;

        $$(".tab-btn", contentTabs).forEach(item => {
            item.classList.toggle("active", item === button);
        });

        update();
    });

    searchInput.addEventListener("input", update);
}

function detailBack() {
    return `
        <button class="secondary-btn" data-back-content>
            ← بازگشت به محتوای من
        </button>
    `;
}

function contentDetail(index) {
    const item = enhancedItems[index];

    if (!item || !pageContent) return;

    let html = "";

    if (item.type === "course") {
        html = `
            <div class="section-title">
                <div>
                    <h2>${item.title}</h2>
                    <p>ویدیوهای آموزشی و سرفصل‌های این دوره</p>
                </div>
            </div>

            ${detailBack()}

            <div class="lesson-layout">
                <section class="video-panel">
                    <video
                        controls
                        poster="https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1200"
                    >
                        <source
                            src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4"
                            type="video/mp4"
                        >
                        مرورگر شما از پخش ویدیو پشتیبانی نمی‌کند.
                    </video>

                    <h3 id="lessonTitle">
                        جلسه اول: آشنایی با مباحث دوره
                    </h3>

                    <p>
                        ویدیوی نمونه برای نمایش ساختار صفحه دوره.
                        پس از اتصال سامانه، ویدیوی واقعی هر جلسه قرار می‌گیرد.
                    </p>
                </section>

                <aside class="lesson-list">
                    <h3>سرفصل‌های دوره</h3>

                    ${[
                        "آشنایی با مباحث دوره",
                        "مرور پیش‌نیازها",
                        "آموزش فصل اول",
                        "حل تمرین‌های فصل اول",
                        "آموزش فصل دوم",
                        "جمع‌بندی و آزمون پایانی"
                    ].map((title, i) => `
                        <button
                            class="lesson-item ${i === 0 ? "selected" : ""}"
                            data-lesson="${i}"
                        >
                            <span>${i + 1}</span>
                            ${title}
                            <small>${i === 0 ? "در حال مشاهده" : "مشاهده جلسه"}</small>
                        </button>
                    `).join("")}
                </aside>
            </div>
        `;
    }

    else if (item.type === "pdf" || item.type === "sample") {
        html = `
            <div class="section-title">
                <div>
                    <h2>${item.title}</h2>
                    <p>
                        ${item.type === "pdf"
                            ? "نمایش جزوه آموزشی"
                            : "نمایش نمونه‌سؤال"}
                    </p>
                </div>
            </div>

            ${detailBack()}

            <div class="pdf-toolbar">
                <strong>${item.title}.pdf</strong>
                <span>نمایشگر PDF</span>
            </div>

            <div class="pdf-viewer">
                <embed
                    title="${item.title}"
                    src="assets/sample.pdf"
                    type="application/pdf"
                >
            </div>

            <p class="subtle">
                فایل PDF فعلی نمونه است. فایل واقعی جزوه یا نمونه‌سؤال
                باید در مسیر مناسب قرار بگیرد و آدرس آن تغییر کند.
            </p>
        `;
    }

    else {
        html = `
            <div class="section-title">
                <div>
                    <h2>${item.title}</h2>
                    <p>آزمون آنلاین تمرینی</p>
                </div>
            </div>

            ${detailBack()}

            <div class="quiz-intro">
                <div class="quiz-symbol">✎</div>

                <h3>آماده شروع آزمون هستی؟</h3>

                <p>
                    به پرسش‌ها پاسخ بده. پس از پایان،
                    نتیجه و تعداد پاسخ‌های درستت نمایش داده می‌شود.
                </p>

                <div class="quiz-rules">
                    <span>● بدون محدودیت تعداد سؤال در بانک آزمون</span>
                    <span>● نمایش نتیجه در پایان</span>
                </div>

                <button class="primary-btn" id="startContentExam">
                    شروع آزمون
                </button>
            </div>
        `;
    }

    pageContent.innerHTML = html;

    if (item.type === "course") {
        $$(".lesson-item").forEach(button => {
            button.addEventListener("click", () => {
                $$(".lesson-item").forEach(item => {
                    item.classList.remove("selected");
                });

                button.classList.add("selected");

                $("#lessonTitle").textContent =
                    `جلسه ${Number(button.dataset.lesson) + 1}: ${button.textContent.trim()}`;

                toast("جلسه انتخاب شد؛ ویدیوی مربوط به آن باید از سامانه دریافت شود.");
            });
        });
    }

    if (item.type === "exam") {
        $("#startContentExam")?.addEventListener("click", () => {
            pageContent.innerHTML = `
                <div class="section-title">
                    <div>
                        <h2>آزمون آنلاین علوم</h2>
                        <p>به سؤال‌ها پاسخ بده و در پایان نتیجه را ببین.</p>
                    </div>
                </div>

                ${detailBack()}

                <div class="quiz-box" id="contentQuiz">
                    <h3>آزمون نمونه</h3>
                    <div id="contentQuizBody"></div>
                </div>
            `;

            startContentExam();
        });
    }
}

const days = [
    "شنبه",
    "یکشنبه",
    "دوشنبه",
    "سه‌شنبه",
    "چهارشنبه"
];

const periods = [
    "۷:۳۰–۸:۱۵",
    "۸:۱۵–۹:۰۰",
    "۹:۱۰–۹:۵۵",
    "۹:۵۵–۱۰:۴۰",
    "۱۰:۵۰–۱۱:۳۵",
    "۱۱:۳۵–۱۲:۲۰",
    "۱۲:۳۰–۱۳:۱۵",
    "۱۳:۱۵–۱۴:۰۰"
];

const schedule = {
    "شنبه": [
        "کار و فناوری",
        "قرآن",
        "تفکر و سبک زندگی",
        "علوم",
        "علوم",
        "ریاضی",
        "مطالعات",
        "ورزش"
    ],

    "یکشنبه": [
        "ریاضی",
        "فارسی",
        "علوم",
        "تفکر",
        "تفکر",
        "مطالعات",
        "فیزیک",
        "فیزیک"
    ],

    "دوشنبه": [
        "فیزیک",
        "ریاضی",
        "زبان انگلیسی",
        "عربی",
        "عربی",
        "ریاضی",
        "آزمایشگاه",
        "آزمایشگاه"
    ],

    "سه‌شنبه": [
        "مطالعات",
        "ریاضی",
        "هدیه‌ها",
        "املا",
        "املا",
        "علوم",
        "فارسی",
        "نگارش"
    ],

    "چهارشنبه": [
        "زیست‌شناسی",
        "نگارش",
        "فرهنگ و هنر",
        "فرهنگ و هنر",
        "فارسی",
        "ورزش",
        "—",
        "—"
    ]
};

function timetableView() {
    let rows = "";

    for (let i = 0; i < periods.length; i++) {
        if ([2, 4, 6].includes(i)) {
            rows += `
                <tr class="break-row">
                    <td colspan="6">زنگ تفریح · ۱۰ دقیقه</td>
                </tr>
            `;
        }

        rows += `
            <tr>
                <td>
                    <strong>زنگ ${i + 1}</strong>
                    <br>
                    ${periods[i]}
                </td>

                ${days.map(day => `
                    <td class="${schedule[day][i] === "—" ? "empty-cell" : ""}">
                        ${schedule[day][i]}
                    </td>
                `).join("")}
            </tr>
        `;
    }

    return `
        <div class="section-title">
            <div>
                <h2>برنامه هفتگی کلاس‌ها</h2>
                <p>برنامه نمونه پایه هشتم · ساعت مدرسه ۷:۳۰ تا ۱۴:۰۰</p>
            </div>

            <span class="subtle">۸ زنگ آموزشی</span>
        </div>

        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th>زنگ / ساعت</th>
                        ${days.map(day => `<th>${day}</th>`).join("")}
                    </tr>
                </thead>

                <tbody>${rows}</tbody>
            </table>
        </div>

        <p class="subtle" style="margin-top:12px">
            توجه: نام درس‌ها و ساعت‌بندی این جدول نمونه است
            و باید با برنامه رسمی مدرسه جایگزین شود.
        </p>
    `;
}

const exams = [
    ["ریاضی", "شنبه", "۱۸", "آذر", "۸:۰۰", "فصل سوم · توان و جذر"],
    ["علوم", "دوشنبه", "۲۰", "آذر", "۱۰:۰۰", "فصل دوم · تغییرهای شیمیایی"],
    ["فارسی", "چهارشنبه", "۲۲", "آذر", "۸:۰۰", "درس‌های ۱ تا ۵"],
    ["زبان انگلیسی", "شنبه", "۲۵", "آذر", "۹:۰۰", "درس دوم و سوم"],
    ["مطالعات اجتماعی", "دوشنبه", "۲۷", "آذر", "۸:۰۰", "درس‌های ۴ تا ۷"]
];

function examsView() {
    return `
        <div class="section-title">
            <div>
                <h2>برنامه امتحانات</h2>
                <p>تاریخ، ساعت و محدوده هر امتحان را بررسی کن.</p>
            </div>
        </div>

        <div class="exam-grid">
            ${exams.map(exam => `
                <article class="exam-card exam-card-clean">
                    <h3>امتحان ${exam[0]}</h3>

                    <p>${exam[5]}</p>

                    <div class="exam-date-text">
                        <strong>تاریخ امتحان</strong>
                        <span>${exam[1]} ${exam[2]} ${exam[3]} ۱۴۰۵</span>
                    </div>

                    <div class="exam-info">
                        <span>ساعت ${exam[4]}</span>
                        <span class="badge">برنامه‌ریزی‌شده</span>
                    </div>
                </article>
            `).join("")}
        </div>
    `;
}

const gradeMonths = [
    "مهر",
    "آبان",
    "آذر",
    "دی",
    "بهمن",
    "اسفند",
    "فروردین",
    "اردیبهشت",
    "خرداد"
];

function gradesView() {
    return `
        <div class="section-title">
            <div>
                <h2>نمرات و پیشرفت تحصیلی</h2>
                <p>
                    کارنامه ماهانه، معدل‌های میان‌ترم و پایان‌ترم
                    و روند پیشرفتت.
                </p>
            </div>
        </div>

        <div class="grade-summary">
            <div class="grade-box">
                <small>معدل میان‌ترم</small>
                <strong>۱۸.۶۷</strong>
            </div>

            <div class="grade-box">
                <small>معدل پایان‌ترم</small>
                <strong>۱۹.۰۲</strong>
            </div>

            <div class="grade-box">
                <small>معدل ماه جاری</small>
                <strong>۱۹.۲۵</strong>
            </div>
        </div>

        <div class="tabs grade-tabs">
            <button class="tab-btn active" data-grade-tab="monthly">
                نمرات ماهانه
            </button>

            <button class="tab-btn" data-grade-tab="midfinal">
                میان‌ترم و پایان‌ترم
            </button>

            <button class="tab-btn" data-grade-tab="monthly-progress">
                پیشرفت ماه‌به‌ماه
            </button>

            <button class="tab-btn" data-grade-tab="term-progress">
                پیشرفت ترمی
            </button>
        </div>

        <div id="gradeContent">
            ${monthlyGrades()}
        </div>

        <p class="subtle" style="margin-top:12px">
            نمره‌ها و معدل‌های این صفحه نمونه‌اند و در نسخه نهایی
            از سامانه آموزشی دریافت می‌شوند.
        </p>
    `;
}

function monthlyGrades() {
    return `
        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th>ماه</th>
                        ${subjects.map(subject => `<th>${subject[0]}</th>`).join("")}
                        <th>معدل ماه</th>
                    </tr>
                </thead>

                <tbody>
                    ${gradeMonths.map((month, i) => `
                        <tr>
                            <td><strong>${month}</strong></td>

                            ${subjects.map((subject, j) => `
                                <td>
                                    ${Math.min(
                                        20,
                                        Math.max(
                                            15,
                                            subject[1] + (((i + j) % 4) - 1.5) * 0.25
                                        )
                                    ).toFixed(2)}
                                </td>
                            `).join("")}

                            <td>
                                <strong>${(18.1 + i * 0.13).toFixed(2)}</strong>
                            </td>
                        </tr>
                    `).join("")}
                </tbody>
            </table>
        </div>
    `;
}

function bindGrades() {
    const tabs = $(".grade-tabs");
    const content = $("#gradeContent");

    if (!tabs || !content) return;

    tabs.addEventListener("click", event => {
        const button = event.target.closest("[data-grade-tab]");

        if (!button) return;

        $$(".tab-btn", tabs).forEach(item => {
            item.classList.toggle("active", item === button);
        });

        const tab = button.dataset.gradeTab;

        let output = "";

        if (tab === "monthly") {
            output = monthlyGrades();
        }

        else if (tab === "midfinal") {
            output = `
                <div class="table-wrap">
                    <table>
                        <thead>
                            <tr>
                                <th>درس</th>
                                <th>مستمر</th>
                                <th>میان‌ترم</th>
                                <th>پایانی</th>
                                <th>پایان‌ترم</th>
                            </tr>
                        </thead>

                        <tbody>
                            ${subjects.map(([name, value]) => `
                                <tr>
                                    <td><strong>${name}</strong></td>
                                    <td>${(value - 0.5).toFixed(2)}</td>
                                    <td>${(value + 0.1).toFixed(2)}</td>
                                    <td>${(value + 0.2).toFixed(2)}</td>
                                    <td><strong>${value.toFixed(2)}</strong></td>
                                </tr>
                            `).join("")}
                        </tbody>
                    </table>
                </div>
            `;
        }

        else if (tab === "monthly-progress") {
            output = `
                <div class="chart-panel">
                    <h3>پیشرفت تحصیلی ماه‌به‌ماه</h3>

                    <div class="monthly-bars">
                        ${gradeMonths.map((month, i) => `
                            <div>
                                <span>${(18.1 + i * 0.13).toFixed(1)}</span>
                                <i style="height:${55 + i * 4}%"></i>
                                <small>${month}</small>
                            </div>
                        `).join("")}
                    </div>
                </div>
            `;
        }

        else if (tab === "term-progress") {
            output = `
                <div class="chart-panel">
                    <h3>پیشرفت تحصیلی ترمی</h3>

                    <div class="term-progress">
                        ${[
                            ["نیم‌سال اول", 18.4],
                            ["نیم‌سال دوم", 19.02]
                        ].map(([name, value]) => `
                            <div class="progress-row">
                                <span>${name}</span>
                                <b>${value}</b>
                            </div>

                            <div class="progress-line">
                                <span style="width:${value * 5}%"></span>
                            </div>
                        `).join("")}
                    </div>
                </div>
            `;
        }

        content.innerHTML = output;
    });
}

const expandedQuestions = [
    {
        q: "کدام سیاره به سیاره سرخ معروف است؟",
        a: ["مریخ", "زهره", "مشتری", "عطارد"],
        c: 0
    },
    {
        q: "حاصل ۸ × ۷ کدام است؟",
        a: ["۵۴", "۵۶", "۶۴", "۴۸"],
        c: 1
    },
    {
        q: "کدام گاز بیشترین سهم را در هوای زمین دارد؟",
        a: ["اکسیژن", "کربن‌دی‌اکسید", "نیتروژن", "هیدروژن"],
        c: 2
    },
    {
        q: "نویسنده شاهنامه کیست؟",
        a: ["سعدی", "حافظ", "فردوسی", "مولوی"],
        c: 2
    },
    {
        q: "واحد اندازه‌گیری نیرو چیست؟",
        a: ["ژول", "نیوتن", "وات", "متر"],
        c: 1
    },
    {
        q: "بزرگ‌ترین اقیانوس جهان کدام است؟",
        a: ["اطلس", "هند", "منجمد شمالی", "آرام"],
        c: 3
    },
    {
        q: "کدام عدد اول است؟",
        a: ["۲۱", "۲۷", "۲۹", "۳۳"],
        c: 2
    },
    {
        q: "گیاهان در فرایند فتوسنتز کدام گاز را جذب می‌کنند؟",
        a: ["اکسیژن", "کربن‌دی‌اکسید", "نیتروژن", "هیدروژن"],
        c: 1
    },
    {
        q: "پایتخت ژاپن کدام شهر است؟",
        a: ["کیوتو", "توکیو", "اوساکا", "هیروشیما"],
        c: 1
    },
    {
        q: "کدام شکل هندسی سه ضلع دارد؟",
        a: ["مربع", "مستطیل", "مثلث", "پنج‌ضلعی"],
        c: 2
    }
];

let activeQuizQuestion = 0;
let activeQuizAnswered = false;
let quizRoundPoints = 0;

function getPoints() {
    try {
        const points = Number(
            localStorage.getItem("schoolClubPoints") || 0
        );

        return Number.isFinite(points) && points >= 0
            ? points
            : 0;
    } catch (error) {
        console.error("دسترسی به امتیازها ممکن نیست:", error);
        return 0;
    }
}

function addPoints(amount) {
    if (!Number.isFinite(amount) || amount <= 0) return;

    const newPoints = getPoints() + amount;

    try {
        localStorage.setItem(
            "schoolClubPoints",
            String(newPoints)
        );
    } catch (error) {
        console.error("ذخیره امتیازها انجام نشد:", error);
        toast("ذخیره امتیازها در مرورگر امکان‌پذیر نیست.");
        return;
    }

    const dashboardPoints = $("#dashboardPoints");
    const walletCoins = $("#walletCoins");

    if (dashboardPoints) {
        dashboardPoints.textContent = newPoints;
    }

    if (walletCoins) {
        walletCoins.textContent = `${newPoints} سکه`;
    }
}

function clubView() {
    return `
        <div class="section-title">
            <div>
                <h2>باشگاه خلاقیت و دانایی</h2>
                <p>
                    هر پاسخ درست یک سکه به کیف پول امتیازهای تو اضافه می‌کند.
                </p>
            </div>

            ${walletMarkup()}
        </div>

        <div class="quiz-box" id="quizBox">
            <div class="quiz-top">
                <span>مسابقه اطلاعات عمومی</span>

                <span>
                    سکه‌های این دور:
                    <b id="roundScore">۰</b>
                </span>
            </div>

            <h2 class="quiz-question" id="quizQuestion"></h2>

            <div class="options" id="quizOptions"></div>

            <div class="quiz-feedback" id="quizFeedback"></div>

            <button class="primary-btn" id="nextQuestion" disabled>
                سؤال بعدی
            </button>
        </div>

        <p class="subtle" style="margin-top:12px">
            مسابقه پایان ثابت ندارد؛ پس از هر پاسخ می‌توانی
            سؤال بعدی را دریافت کنی.
        </p>
    `;
}

function bindQuiz() {
    activeQuizQuestion = 0;
    activeQuizAnswered = false;
    quizRoundPoints = 0;

    drawEndlessQuestion();
}

function drawEndlessQuestion() {
    const question =
        expandedQuestions[
            activeQuizQuestion % expandedQuestions.length
        ];

    const questionElement = $("#quizQuestion");
    const optionsElement = $("#quizOptions");
    const feedbackElement = $("#quizFeedback");
    const nextButton = $("#nextQuestion");
    const scoreElement = $("#roundScore");

    if (
        !questionElement ||
        !optionsElement ||
        !feedbackElement ||
        !nextButton ||
        !scoreElement
    ) {
        return;
    }

    questionElement.textContent = question.q;
    feedbackElement.textContent = "";

    nextButton.disabled = true;
    nextButton.textContent = "سؤال بعدی";

    scoreElement.textContent = quizRoundPoints;

    optionsElement.innerHTML = question.a.map((answer, index) => `
        <button class="option-btn" data-answer="${index}">
            ${["الف", "ب", "ج", "د"][index]}) ${answer}
        </button>
    `).join("");

    optionsElement.onclick = event => {
        const button = event.target.closest("[data-answer]");

        if (!button || activeQuizAnswered) return;

        activeQuizAnswered = true;

        const selectedAnswer = Number(button.dataset.answer);
        const correctAnswer = question.c;

        $$(".option-btn", optionsElement).forEach((option, index) => {
            option.disabled = true;

            if (index === correctAnswer) {
                option.classList.add("correct");
            }

            if (
                index === selectedAnswer &&
                selectedAnswer !== correctAnswer
            ) {
                option.classList.add("wrong");
            }
        });

        if (selectedAnswer === correctAnswer) {
            quizRoundPoints++;

            addPoints(1);

            feedbackElement.textContent =
                "آفرین! یک سکه به کیف پولت اضافه شد.";

            feedbackElement.style.color = "var(--green)";
        } else {
            feedbackElement.textContent =
                `پاسخ درست: ${question.a[correctAnswer]}`;

            feedbackElement.style.color = "var(--red)";
        }

        scoreElement.textContent = quizRoundPoints;

        nextButton.disabled = false;
    };

    nextButton.onclick = () => {
        if (!activeQuizAnswered) return;

        activeQuizQuestion++;
        activeQuizAnswered = false;

        drawEndlessQuestion();
    };
}

function startContentExam() {
    let questionIndex = 0;
    let score = 0;
    let answered = false;

    const questionCount = 5;

    const drawQuestion = () => {
        const question = expandedQuestions[
            questionIndex % expandedQuestions.length
        ];

        answered = false;

        $("#contentQuizBody").innerHTML = `
            <div class="quiz-top">
                <span>
                    سؤال ${questionIndex + 1} از ${questionCount}
                </span>

                <span>
                    پاسخ‌های درست: <b>${score}</b>
                </span>
            </div>

            <p class="quiz-question">${question.q}</p>

            <div class="options">
                ${question.a.map((answer, index) => `
                    <button class="option-btn" data-opt="${index}">
                        ${["الف", "ب", "ج", "د"][index]}) ${answer}
                    </button>
                `).join("")}
            </div>

            <p class="quiz-feedback" id="examFeedback"></p>

            <button class="primary-btn" id="examNext" disabled>
                ${questionIndex === questionCount - 1
                    ? "پایان آزمون"
                    : "سؤال بعدی"}
            </button>
        `;

        const options = $$("#contentQuizBody [data-opt]");

        options.forEach(button => {
            button.addEventListener("click", () => {
                if (answered) return;

                answered = true;

                const selected = Number(button.dataset.opt);
                const correct = question.c;

                options.forEach((option, index) => {
                    option.disabled = true;

                    if (index === correct) {
                        option.classList.add("correct");
                    }

                    if (
                        index === selected &&
                        selected !== correct
                    ) {
                        option.classList.add("wrong");
                    }
                });

                if (selected === correct) {
                    score++;

                    $("#examFeedback").textContent =
                        "پاسخ درست بود.";
                } else {
                    $("#examFeedback").textContent =
                        `پاسخ درست: ${question.a[correct]}`;
                }

                $("#examNext").disabled = false;
            });
        });

        $("#examNext").addEventListener("click", () => {
            if (!answered) return;

            questionIndex++;

            if (questionIndex >= questionCount) {
                showExamResult();
            } else {
                drawQuestion();
            }
        });
    };

    const showExamResult = () => {
        $("#contentQuizBody").innerHTML = `
            <div class="quiz-result">
                <span class="badge">آزمون به پایان رسید</span>

                <h2>نتیجه آزمون</h2>

                <strong>${score} از ${questionCount}</strong>

                <p>
                    ${
                        score >= 4
                            ? "عملکرد خیلی خوبی داشتی!"
                            : score >= 2
                                ? "خوب بود؛ با تمرین بیشتر بهتر می‌شوی."
                                : "بهتر است یک بار دیگر مطالب را مرور کنی."
                    }
                </p>

                <button class="primary-btn" data-back-content>
                    بازگشت به محتوا
                </button>
            </div>
        `;
    };

    drawQuestion();
}

const newsImages = [
    "https://images.unsplash.com/photo-1509062522246-3755977927d7?w=900",
    "https://images.unsplash.com/photo-1560785496-3c9d27877182?w=900",
    "https://images.unsplash.com/photo-1529390079861-591de354faf5?w=900"
];

function newsView() {
    return `
        <section class="news-page-heading">
            <span>تازه‌های مدرسه</span>

            <h2>اخبار و اطلاعیه‌ها</h2>

            <p>
                از آخرین رویدادها، برنامه‌ها و اطلاعیه‌های مدرسه باخبر شوید.
            </p>
        </section>

        <div class="news-filters" id="newsFilters">
            ${
                [
                    "همه اخبار",
                    "آموزشی",
                    "فرهنگی",
                    "ورزشی",
                    "مدیریت",
                    "اردوها و جشنواره‌ها",
                    "مسابقات",
                    "جشن‌ها"
                ].map((category, index) => `
                    <button
                        class="news-filter ${index === 0 ? "active" : ""}"
                        data-category="${category}"
                    >
                        ${category}
                    </button>
                `).join("")
            }
        </div>

        <div class="news-grid news-grid-reference" id="newsGrid">
            ${referenceNewsCards(news)}
        </div>
    `;
}

function referenceNewsCards(items) {
    return items.map(item => {
        const index = news.indexOf(item);

        return `
            <article class="news-card news-card-reference">
                <img
                    src="${newsImages[index % newsImages.length]}"
                    alt="تصویر خبر مدرسه"
                >

                <div class="news-card-content">
                    <div class="news-meta">
                        <span>${item.date}</span>
                        <b>${item.category}</b>
                    </div>

                    <h3>${item.title}</h3>

                    <p>${item.desc}</p>

                    <button
                        class="news-read-more"
                        data-news="${index}"
                    >
                        ← ادامه مطلب
                    </button>
                </div>
            </article>
        `;
    }).join("");
}

function bindNews() {
    const filters = $("#newsFilters");
    const grid = $("#newsGrid");

    if (!filters || !grid) return;

    let selectedCategory = "همه اخبار";

    const updateNews = () => {
        const filteredNews = news.filter(item => {
            return (
                selectedCategory === "همه اخبار" ||
                item.category === selectedCategory
            );
        });

        grid.innerHTML = filteredNews.length
            ? referenceNewsCards(filteredNews)
            : "<p>خبری در این دسته ثبت نشده است.</p>";
    };

    filters.addEventListener("click", event => {
        const button = event.target.closest("[data-category]");

        if (!button) return;

        selectedCategory = button.dataset.category;

        $$(".news-filter", filters).forEach(item => {
            item.classList.toggle("active", item === button);
        });

        updateNews();
    });

    grid.addEventListener("click", event => {
        const button = event.target.closest("[data-news]");

        if (!button) return;

        const item = news[Number(button.dataset.news)];

        if (!item) return;

        alert(
            `${item.title}\n\n${item.desc}\n\n${item.date}`
        );
    });
}

function loadMessages() {
    try {
        const messages = JSON.parse(
            localStorage.getItem("studentMessages") || "[]"
        );

        return Array.isArray(messages) ? messages : [];
    } catch (error) {
        console.error("خواندن پیام‌ها ناموفق بود:", error);
        return [];
    }
}

function escapeHtml(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[char]);
}

function counselingView() {
    return `
        <section class="counseling-page">
            <div class="section-title">
                <div>
                    <h2>ارتباط با مشاور</h2>
                    <p>
                        می‌توانی پرسش‌ها و درخواست‌های خود را اینجا ثبت کنی.
                    </p>
                </div>
            </div>

            <div class="chat-container">
                <div class="chat-header">
                    <div class="chat-avatar">م</div>

                    <div>
                        <h3>مشاور مدرسه</h3>
                        <span>سامانه ارتباط با مشاور</span>
                    </div>
                </div>

                <div class="chat-messages" id="chatMessages"></div>

                <form class="chat-form" id="chatForm">
                    <input
                        type="text"
                        id="chatInput"
                        placeholder="پیام خود را بنویس..."
                        autocomplete="off"
                        required
                    >

                    <button type="submit">
                        ارسال
                    </button>
                </form>
            </div>

            <p class="subtle">
                توجه: پیام‌های این نسخه آزمایشی فقط در مرورگر ذخیره می‌شوند.
            </p>
        </section>
    `;
}

function bindChat() {
    const messagesContainer = $("#chatMessages");
    const form = $("#chatForm");
    const input = $("#chatInput");

    if (!messagesContainer || !form || !input) return;

    const messages = loadMessages();

    const drawMessages = () => {
        if (!messages.length) {
            messagesContainer.innerHTML = `
                <div class="chat-empty">
                    هنوز پیامی ثبت نشده است.
                </div>
            `;

            return;
        }

        messagesContainer.innerHTML = messages.map(message => `
            <div class="chat-message ${message.sender === "student" ? "sent" : "received"}">
                <p>${escapeHtml(message.text)}</p>

                <small>${escapeHtml(message.time)}</small>
            </div>
        `).join("");

        messagesContainer.scrollTop =
            messagesContainer.scrollHeight;
    };

    drawMessages();

    form.addEventListener("submit", event => {
        event.preventDefault();

        const messageText = input.value.trim();

        if (!messageText) return;

        const now = new Date();

        const time = now.toLocaleTimeString("fa-IR", {
            hour: "2-digit",
            minute: "2-digit"
        });

        messages.push({
            sender: "student",
            text: messageText,
            time
        });

        try {
            localStorage.setItem(
                "studentMessages",
                JSON.stringify(messages)
            );
        } catch (error) {
            toast("ذخیره پیام امکان‌پذیر نیست.");
            return;
        }

        input.value = "";

        drawMessages();

        toast("پیام در مرورگر ذخیره شد.");
    });
}

function settingsView() {
    return `
        <div class="section-title">
            <div>
                <h2>تنظیمات حساب کاربری</h2>
                <p>
                    اطلاعات حساب خود را مشاهده و بررسی کن.
                </p>
            </div>
        </div>

        <form class="settings-form" id="settingsForm">
            <div class="form-group">
                <label for="settingName">نام و نام خانوادگی</label>

                <input
                    type="text"
                    id="settingName"
                    value="${escapeHtml(studentName)}"
                    required
                >
            </div>

            <div class="form-group">
                <label for="settingGrade">پایه تحصیلی</label>

                <input
                    type="text"
                    id="settingGrade"
                    value="${escapeHtml(studentGrade)}"
                    readonly
                >
            </div>

            <div class="form-group">
                <label for="settingClassroom">کلاس</label>

                <input
                    type="text"
                    id="settingClassroom"
                    value="${escapeHtml(studentClassroom || "تعیین نشده")}"
                    readonly
                >
            </div>

            <div class="form-group">
                <label for="settingNumber">شماره دانش‌آموزی</label>

                <input
                    type="text"
                    id="settingNumber"
                    value="${escapeHtml(studentNumber)}"
                    readonly
                >
            </div>

            <button type="submit" class="primary-btn">
                ذخیره تغییرات
            </button>
        </form>
    `;
}

function bindSettings() {
    const form = $("#settingsForm");

    if (!form) return;

    form.addEventListener("submit", event => {
        event.preventDefault();

        const name = $("#settingName").value.trim();

        if (!name) {
            toast("نام و نام خانوادگی نمی‌تواند خالی باشد.");
            return;
        }

        toast(
            "این فرم هنوز به سرور متصل نشده است؛ تغییرات ذخیره نشدند."
        );
    });
}

pageContent.addEventListener("click", event => {
    const openButton = event.target.closest("[data-open-content]");

    if (openButton) {
        const index = Number(openButton.dataset.openContent);

        if (Number.isInteger(index)) {
            contentDetail(index);
        }

        return;
    }

    const backButton = event.target.closest("[data-back-content]");

    if (backButton) {
        contentView();
        bindContent();
    }
});
render("dashboard");
