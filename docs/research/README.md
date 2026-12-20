# Sidecar Research

[Open the public dashboard](https://sidecar-research.cherry-crumb-9011.chatgpt.site) · [View daily totals](contributions.json) · [Inspect the counting script](aggregate.py)

The dashboard measures voluntary computing time and completed tasks by research area. The initial report has no confirmed results. Publishing this page does not enroll any devices, start research jobs or change fees.

## Reading the numbers

- A compute hour is one device working for one hour on a confirmed task. Two devices working for an hour each contribute two compute hours. Device speed varies, so hours measure donated time.
- Count a completed task once, on its confirmation date in UTC. Include only work with participant consent, a research provider’s confirmation, and measured active time. Exclude mining, pending or rejected work, idle time, simulations used for testing, and duplicates.
- Use the provider’s project classification. A volunteer’s disease preference alone cannot assign credit. Use `other` for a known medical focus outside the listed diseases. A missing focus goes to `unclassified` and stays out of the count of supported areas.
- Each area’s percentage is its share of total confirmed time, including unclassified time in the denominator. A dash means no time was confirmed in that period.
- Seven-day and 30-day views include the report date. All-time totals include the complete published history. The dashboard checks for a new report at page load. If the feed is unavailable it labels the bundled snapshot as a saved report.

## Public data

The `sidecar-research-v1` report has a UTC date called `through` and an array called `days`. Each row combines one date and one area and contains only `date`, `area`, `seconds` and `tasks`. Allowed area keys are `cancer`, `alzheimers`, `parkinsons`, `other` and `unclassified`. Days with no results have no rows. Export CSV includes the exact number of seconds for each area.

## Preparing a report

Keep raw records outside the public repository. First verify provider confirmation, consent, measured device time and project classification privately. The [offline aggregation script](aggregate.py) trusts reviewed inputs. It does not verify provider receipts or contact any external service.

Use a complete private JSON Lines ledger with one current record per task. Each record has a globally unique opaque task `id`, UTC confirmation `date` (YYYY-MM-DD), `area` or null, whole active `seconds`, a boolean `consented` and a `status` of `confirmed`, `pending`, `rejected` or `test`. Identical repeats count once. Conflicting repeats stop the export. Only confirmed, consented work contributes.

Run the script locally using Python 3.10 or later, with the private ledger on standard input and the final report date supplied to `--through`. Review the new output and compare with the last report before replacing `contributions.json`. Do not publish source records, task IDs, volunteer or device identifiers, wallet addresses, raw logs or credentials. Small groups can be identifiable, so withhold a report if its totals could identify a participant.
