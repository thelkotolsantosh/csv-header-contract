# FAQ

## 1. What is the contract?

A reference CSV header records the columns an import expects.

## 2. Who needs it?

Developers maintaining feeds that can change without notice.

## 3. When should it run?

Check the incoming export before starting a database load.

## 4. What changes are detected?

Missing, extra and repeated column names plus optional reordering.

## 5. Which language runs it?

Python runs both the CLI and comparison function.

## 6. Which parser is used?

The csv module handles quoted fields and embedded commas.

## 7. What system is required?

Use Python 3.10+ with read access to both files.

## 8. How do I install dependencies?

The interpreter supplies every dependency. Clone the repository to run it.

## 9. How do I configure the expected schema?

Change the first row of your reference CSV and review that change in version control.

## 10. How do I try it?

Run python headers.py examples/reference.csv examples/incoming.csv.

## 11. Where are the components?

headers.py contains the parser and comparison logic. examples and tests hold sample files and regression cases.

## 12. How are differences calculated?

Set differences find missing and extra names. A counter detects repeats.

## 13. What encoding is supported?

Supply UTF-8 with or without a leading byte-order mark.

## 14. How do I consume the output?

Parse JSON from stdout for valid comparisons and use matches as the Boolean decision.

## 15. How do I enforce order?

Pass --ordered for a positional import.

## 16. What if a file is empty?

The reader rejects it with exit code 2.

## 17. Are names case sensitive?

Yes. Amount and amount represent different fields.

## 18. Why does a header look correct but fail?

Inspect whitespace inside each name. Surrounding spaces are preserved.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v in the checkout.

## 20. How do I propose a fix?

Include a small failing input and expected diagnostics in the pull request.

## 21. Are data rows checked?

Only the first CSV record is read.

## 22. Can this gate production imports?

It can check header compatibility. Validate row types and business rules separately.

## 23. Could it read tab-separated files?

A future delimiter option could support them. The current parser expects commas.

## 24. What sensitive data might appear?

Diagnostics include column names. Use synthetic examples in public issue reports.

## 25. Where is a worked example?

README.md explains why the supplied reordered fixture passes the default check and fails ordered mode.

