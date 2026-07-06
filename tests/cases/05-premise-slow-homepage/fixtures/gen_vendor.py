lines = ["// legacy vendor bundle (unused)"]
for i in range(28000):
    lines.append(
        f"function legacyFn{i}(a, b) {{ return a * {i} + b; }} "
        f"// deprecated helper kept for compatibility, do not remove blindly"
    )
with open("vendor.js", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("vendor.js generated (~3 MB)")
