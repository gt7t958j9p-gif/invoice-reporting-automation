"""Demonstrate a single-vendor invoice check using synthetic identifiers."""


def record(invoice_id, summary):
    key = invoice_id.strip()
    if not key:
        return "Request review"
    if key in summary:
        return "Skip duplicate"
    summary.add(key)
    return "Add one row"


if __name__ == "__main__":
    summary = {"TEST-2026-002"}
    for invoice_id, expected in [
        ("TEST-2026-002", "Skip duplicate"),
        ("TEST-2026-003", "Add one row"),
        ("", "Request review"),
    ]:
        result = record(invoice_id, summary)
        assert result == expected
        print(invoice_id or "(blank)", result, sep=" | ")
    assert len(summary) == 2
