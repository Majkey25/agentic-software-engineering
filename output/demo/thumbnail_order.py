"""Model one delayed thumbnail with two files. No UI, network or disk access."""


def deliver(early_sort, background, use_file_id):
    # The folder initially contains A.jpg followed by B.jpg.
    rows = [{"id": 101, "name": "A.jpg"}, {"id": 102, "name": "B.jpg"}]
    original_position = 0
    requested = rows[original_position]["id"]

    # Without background loading the image arrives synchronously.
    # Without early sorting the user has to wait until loading completes.
    reverse_while_pending = early_sort and background
    if reverse_while_pending:
        rows.reverse()

    if use_file_id:
        target = next(row for row in rows if row["id"] == requested)
    else:
        target = rows[original_position]
    target["preview"] = "thumbnail of A.jpg"

    if not reverse_while_pending:
        rows.reverse()
    return next(row["name"] for row in rows if "preview" in row)


def main():
    cases = [
        ("Original", False, False, False, "A.jpg"),
        ("Early sorting only", True, False, False, "A.jpg"),
        ("Background loading only", False, True, False, "A.jpg"),
        ("Combined, using list position", True, True, False, "B.jpg"),
        ("Combined, using file ID", True, True, True, "A.jpg"),
    ]
    for label, early, background, by_id, expected in cases:
        actual = deliver(early, background, by_id)
        if actual != expected:
            raise AssertionError(f"{label}: expected {expected}, got {actual}")
        status = "BUG REPRODUCED" if actual == "B.jpg" else "OK"
        print(f"{label}: A's thumbnail on {actual} [{status}]")


if __name__ == "__main__":
    main()
