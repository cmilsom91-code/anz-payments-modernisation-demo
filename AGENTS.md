# Enterprise Banking Paved-Road Guardrails
- All XML parsing MUST mitigate XXE attacks (use `defusedxml`).
- All financial calculations MUST use `decimal.Decimal` instead of floating-point `float` to prevent rounding drift.
- Every refactored module requires >=90% `pytest` coverage including edge cases (negative amounts, invalid BSB, malformed XML).
- All dependency upgrades must pass existing tests and leave an audit trail in the PR description.
