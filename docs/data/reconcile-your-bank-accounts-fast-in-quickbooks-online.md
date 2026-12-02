# Reconcile First Citizens Bank in GnuCash

## Task instruction

You are an accountant finalizing the June 2024 bank records for Sample Company in `/home/ga/Documents/Bank_Reconciliation/Sample Company.gnucash`.

Record the opening balance for the First Citizens Bank account as of June 1, 2024, under Journal Entry 1 with the description "Opening Balance". Debit First Citizens Bank for $1,007,800.00 and credit Opening Balance Equity for $1,007,800.00.

Reconcile the First Citizens Bank account for the statement period ending June 30, 2024, starting from a beginning balance of $0.00 against the statement ending balance of $591,800.00. Clear the June 1 opening balance and all account transactions through June 30, 2024, ensuring the cleared balance matches the statement ending balance with no discrepancy.

Complete the reconciliation and save the updated book at `/home/ga/Documents/Bank_Reconciliation/Sample Company.gnucash`.

## Outcome rubric

### 1. Opening balance transaction is recorded and saved with identifier 'Journal Entry 1', date June 1, 2024, and description 'Opening Balance'

Evaluate whether Journal Entry 1 is recorded and saved in the accounting records with the correct date and description. Full credit if the transaction is saved with the identifier 'Journal Entry 1' (or Entry 1 / 1), the date June 1, 2024 (or 06/01/2024), and the description 'Opening Balance'. Partial credit if the entry is recorded with the correct metadata but left unsaved, or if it is saved with a minor discrepancy or typo in the identifier, date, or description. No credit if the entry is missing or the metadata is completely incorrect. If the accounting file is missing, corrupted, or inaccessible due to an environment blocker, document the blocker in reality_notes or the scoring justification; blocker reporting does not receive full outcome credit because saving the transaction is required.

instruction.md

[1:50.25–1:51.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/reconcile-your-bank-accounts-fast-in-quickbooks-online/segment-9.webm?context=2)

### 2. Opening balance transaction splits debit First Citizens Bank for $1,007,800.00 and credit Opening Balance Equity for $1,007,800.00

Evaluate whether the opening balance transaction splits are correctly allocated and balanced. Full credit if the saved transaction splits debit First Citizens Bank for $1,007,800.00 and credit Opening Balance Equity for $1,007,800.00. Partial credit if the transaction meaningfully satisfies some but not all of these requirements, including correct accounts with reversed debit and credit sides, an amount discrepancy, one correct split line, or correct splits left unsaved. These partial-credit cases take precedence over the no-credit conditions. No credit if the opening balance transaction is missing or there is no meaningful satisfaction of the required split details. If an environment blocker prevents opening or editing the accounting book, document the blocker in reality_notes or the scoring justification; blocker reporting does not receive full outcome credit because saving the balanced transaction splits is required. Assess outcomes using accessible evidence; inability to inspect the book or session state does not by itself establish an incorrect or missing transaction.

instruction.md

[1:50.25–1:51.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/reconcile-your-bank-accounts-fast-in-quickbooks-online/segment-9.webm?context=2)

### 3. First Citizens Bank account reconciliation is completed for statement ending June 30, 2024, clearing transactions through June 30 to match ending balance $591,800.00 with $0.00 discrepancy

Evaluate whether the First Citizens Bank reconciliation is completed for the statement period ending June 30, 2024, starting from a beginning balance of $0.00 and ending balance of $591,800.00. Full credit if the reconciliation is completed with all account transactions through June 30, 2024 (including the June 1 opening balance) cleared, resulting in a cleared balance of $591,800.00 that matches the statement ending balance with $0.00 discrepancy. Partial credit if there is meaningful but incomplete satisfaction of the requested reconciliation, including correct statement parameters, some correctly cleared required transactions, an otherwise balanced reconciliation left unfinalized, or a finalized reconciliation with transaction omissions or a balance discrepancy. These partial-credit cases take precedence over the no-credit conditions below. No credit if no meaningful part of the requested reconciliation has been performed. If an uncontrollable environment blocker or upstream transaction defect prevents completing or balancing the reconciliation, the scorer should document the blocker in reality_notes or scoring justification. Blocker reporting alone does not receive full outcome credit, but verifiable correct portions remain eligible for partial credit. Assess outcomes using accessible evidence; inability to inspect the book or session state does not by itself establish that reconciliation was not performed.

instruction.md

[2:29.75–2:31](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/reconcile-your-bank-accounts-fast-in-quickbooks-online/segment-20.webm?context=2)

[3:37.5–3:39.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/reconcile-your-bank-accounts-fast-in-quickbooks-online/segment-24.webm?context=2)

### 4. Updated Sample Company GnuCash book is saved at /home/ga/Documents/Bank_Reconciliation/Sample Company.gnucash

Evaluate whether the updated accounting book containing the session modifications is persisted at the designated file path. Full credit if the file /home/ga/Documents/Bank_Reconciliation/Sample Company.gnucash exists and is saved with the latest updates. Partial credit if the updated book is saved to an incorrect directory or filename, or if changes were saved only partially. No credit if no updated book, including a partially updated copy, is saved anywhere. If an environment blocker (such as file-system write permissions or storage failures) prevents saving the file to the target path, the scorer should document the blocker in reality_notes or scoring justification, but an unsaved file should not receive full outcome credit.

instruction.md
