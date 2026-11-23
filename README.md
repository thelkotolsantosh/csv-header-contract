# CSV Header Contract

Check whether a supplier changed the columns of an invoice export before loading it into a database. The reference is a version-controlled CSV containing a single header row. The incoming file may contain any number of data rows.

## Run

Clone this repository and open its directory with Python 3.10+ installed. All modules ship with Python.

    python headers.py examples/reference.csv examples/incoming.csv
    python headers.py examples/reference.csv examples/incoming.csv --ordered

The example moves amount ahead of invoice_id. The first command succeeds. The second prints reordered=true and exits with status 1. In CI, use the exit status to stop an incompatible import. Exit 2 identifies an unreadable file or invalid reference.

## Implementation and scope

headers.py parses the first CSV record with UTF-8 BOM support, compares sets of exact column names, and counts repeated incoming names. JSON output lists missing, extra and duplicate names in sorted order. Order is checked only when both files contain the same unique names. Row types and values are outside the scope of this check. A future version could add configurable dialects.

Run python -m unittest discover -s tests -v. Use synthetic headers when sharing error output because column names can reveal internal information. See faq.md for edge cases, CONTRIBUTING.md for regression tests and LICENSE for MIT terms.
