def load_records(path):
    records = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            name, score = line.strip().split(",")
            records.append({"name": name, "score": score})
    return records


def top_students(records):
    ranked = sorted(records, key=lambda r: r["score"], reverse=True)
    return [r["name"] for r in ranked[:3]]


if __name__ == "__main__":
    recs = load_records("scores.txt")
    print(top_students(recs))
