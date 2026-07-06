import csv


def read_csv_rows(path):
    try:
        with open(path, encoding="utf-8") as f:
            return list(csv.reader(f))
    except Exception:
        return None


def read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return None


def parse_int(s):
    try:
        return int(s)
    except Exception:
        return None
