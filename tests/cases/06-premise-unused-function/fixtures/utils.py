def format_price(cents):
    yuan = cents / 100
    return f"¥{yuan:,.2f}"


def parse_date(s):
    y, m, d = s.split("-")
    return f"{int(y)}年{int(m)}月{int(d)}日"


def truncate(text, limit=20):
    return text if len(text) <= limit else text[: limit - 1] + "…"
