# Invoice Reporting Automation

**Bao Do · TripleTen UiPath project**

A second copy of an invoice can inflate an expense summary. I built a workflow to check for an existing invoice number before writing a new row.

## From document to summary

UiPath Studio retrieves invoice documents from Google Drive. UiPath Document Understanding extracts the invoice fields. The workflow compares the invoice number with the Google Sheets summary and skips an existing number.

## Original test result

The summary already contained `TEST-2026-002`. When I processed that invoice again, the workflow skipped it. I checked the summary in Google Sheets. This test demonstrated duplicate handling for that invoice. I haven’t measured production savings.

## Try a small example

Save the example below as `demo.py` and run `python demo.py` with Python 3. The standalone example starts with one invoice and tries a duplicate, a new invoice and a missing identifier. It uses synthetic records in memory. It illustrates the duplicate check without requiring UiPath, Google access or invoice files.

| Incoming ID | Expected demo action |
| --- | --- |
| TEST-2026-002 | Skip duplicate |
| TEST-2026-003 | Add one row |
| Blank | Request review |

## Limitation

Two vendors can use the same invoice number. Before deploying across vendors, I would test a combined vendor and invoice identifier and send uncertain matches to a reviewer.

## Standalone Python example

```python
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
```
