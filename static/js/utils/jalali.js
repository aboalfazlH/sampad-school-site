const JalaliDate = {

    months: [
        "فروردین",
        "اردیبهشت",
        "خرداد",
        "تیر",
        "مرداد",
        "شهریور",
        "مهر",
        "آبان",
        "آذر",
        "دی",
        "بهمن",
        "اسفند"
    ],

    format(date, separator = "/") {

        if (!date) return "";

        const parsedDate = new Date(date);

        if (isNaN(parsedDate.getTime())) return "";

        const parts = new Intl.DateTimeFormat(
            "en-US-u-ca-persian",
            {
                year: "numeric",
                month: "numeric",
                day: "numeric",
                timeZone: "UTC"
            }
        ).formatToParts(parsedDate);

        const get = type =>
            parts.find(part => part.type === type)?.value;

        const year = get("year");
        const month = Number(get("month"));
        const day = get("day");

        return `${year} ${this.months[month - 1]} ${day}`;
    },

    today() {
        return this.format(new Date());
    }
};