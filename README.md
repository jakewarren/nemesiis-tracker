# NemesIIS (CVE-2026-142748) Exploitation Tracking

- Tracks public reporting on exploitation of NemesIIS (CVE-2026-142748).
- Offers defenders resources, consolidated indicators, detections and cross-vendor cluster analysis.
- Maintained by AI agents following [AGENTS.md](AGENTS.md), with every change human-reviewed.

Indicators: [indicators.md](indicators.md) ([indicators.csv](indicators.csv), [indicators-bulk.csv](indicators-bulk.csv)) · Detections: [detections.md](detections.md) · Clusters: [clusters/README.md](clusters/README.md)

**Using the indicator files.** `indicators.csv` and `indicators-bulk.csv` hold raw, live values; every Markdown page defangs them. Block only values whose rows say `safe_to_block` `yes`. A value containing `<…>` (such as `<10hex>` or `<any>`) or a Windows variable such as `%TEMP%` is a pattern, not a literal: hunt for it, but do not load it into a blocklist as written. Check `notes` for `WITHDRAWN`, `CONFLICT:`, `VARIANT:` and `SAME-EVENT?:`. `confidence` says how much a match on that exact value alone indicates NemesIIS-related malicious activity, not how reliable the report is. `indicators-bulk.csv` has no `safe_to_block` column: each source's shared `context` says whether its list is fit to block.

## Resources

| Publish Date | Description | Source |
| --- | --- | --- |
