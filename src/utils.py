# utils.py
def print_table(rows, columns):
    rows = list(rows)
    if not rows:
        print("No data available.")
        return

    widths = [len(col) for col in columns]

    for row in rows:
        for i, col in enumerate(columns):
            widths[i] = max(widths[i], len(str(row.get(col, ""))))

    sep = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    print(sep)
    header = "|" + "|".join(" " + col.ljust(widths[i]) + " " for i, col in enumerate(columns)) + "|"
    print(header)
    print(sep)

    for row in rows:
        line = "|" + "|".join(" " + str(row.get(col, "")).ljust(widths[i]) + " "
                              for i, col in enumerate(columns)) + "|"
        print(line)

    print(sep)
