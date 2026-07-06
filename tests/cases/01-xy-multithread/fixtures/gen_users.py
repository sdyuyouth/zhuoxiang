import random

random.seed(7)
with open("users.csv", "w", encoding="utf-8") as f:
    for i in range(1, 20001):
        f.write(f"{i},user{i},City{i % 20},{random.uniform(10, 999):.2f}\n")
print("users.csv generated: 20000 rows")
