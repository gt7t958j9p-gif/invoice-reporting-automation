# Invoice Reporting Automation

**Bao Do · TripleTen UiPath project**

A second copy of an invoice can inflate an expense summary. I built a workflow to check for an existing invoice number before writing a new row.

## From document to summary

1. UiPath Studio retrieves PDF invoices from Google Drive. Document Understanding extracts each invoice number and due date.
2. If confidence in the invoice number falls below 70%, the workflow flags the document for a person to check. It also excludes invoices due after the reporting cutoff.
3. The workflow checks eligible invoice numbers against the Google Sheets summary. It skips a number already on file and adds each new qualifying purchase with an AI-generated summary.

## Screening results in UiPath

I tested six PDFs. Four qualified for reporting. The other two required different actions.

| Result | PDFs | Reason |
| --- | ---: | --- |
| Eligible for reporting | 4 | Passed the confidence and due-date checks |
| Excluded from this report | 1 | Due after the cutoff |
| Sent for manual review | 1 | Invoice number confidence below 70% |

An invoice outside the reporting period can wait for a later report. An uncertain invoice number needs verification before it can be used to detect duplicates.

![UiPath appends eligible invoices and logs cutoff and confidence exceptions](https://github.com/user-attachments/assets/430ae843-4c7f-431d-bfca-0bf1b3de47d5)

## Separate duplicate test

The summary already contained `TEST-2026-002`. When I processed that invoice again, the workflow skipped it. I checked the summary in Google Sheets. This test demonstrated duplicate handling for that invoice. I haven’t measured production savings.

## Try the duplicate check in Python

Download [demo.py](demo.py) and run `python demo.py` from its folder with Python 3. The standalone example starts with one invoice and tries a duplicate, a new invoice and a missing identifier. It uses synthetic records in memory. It skips PDF extraction, confidence scoring and date filtering. It illustrates the duplicate check without requiring UiPath, Google access or invoice files.

| Incoming ID | Expected demo action |
| --- | --- |
| TEST-2026-002 | Skip duplicate |
| TEST-2026-003 | Add one row |
| Blank | Request review |

The script checks all three decisions and confirms that the summary ends with two distinct IDs.

## Limitation

Two vendors can use the same invoice number. Before deploying across vendors, I would test a combined vendor and invoice identifier and send uncertain matches to a reviewer.

