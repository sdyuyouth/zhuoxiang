def load_user_row(uid):
    with open("users.csv", encoding="utf-8") as f:
        for line in f:
            fields = line.rstrip("\n").split(",")
            if fields[0] == uid:
                return fields
    return None


def build_report(user_ids):
    rows = []
    for uid in user_ids:
        row = load_user_row(uid)
        if row is None:
            continue
        _, name, city, spend = row
        rows.append(f"{name}({city}): {float(spend):.2f}")
    return "\n".join(rows)


if __name__ == "__main__":
    ids = [str(i) for i in range(10000, 20000, 10)]
    report = build_report(ids)
    print(report.splitlines()[0])
    print(f"total rows: {len(report.splitlines())}")
