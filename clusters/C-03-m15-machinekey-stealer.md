# C-03: m15.dll machineKey stealer against RD Web Access

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-14

## Bottom line

We assess that the 29 RD Web Access hosts in one Huntress wave probably (likely, 55–80%) saw one kit, a machineKey stealer: Huntress describes one campaign with one attack chain, an 8 KB .NET DLL (`m15.dll`) delivered in base64 chunks, against one target type within two hours. That grouping is Huntress's and cannot be checked without a hash; the file name alone is too short to tie a new sighting to this activity, so it is a generic value with no cluster tag. Huntress names no operator, so one operator is not shown.

The grade covers that wave only: Remote Desktop gateways and servers running the IIS-based RD Web Access, 29 hosts between 17:16 and 19:15 UTC (date not stated; probably 2026-12-09, as Update #3 was posted at 2026-12-10T04:00Z). The DLL arrived in small base64 chunks over many sessions and was reassembled on the host; from its strings, Huntress says it injects into IIS request handling in memory and steals the ASP.NET `machineKey`, including keys IIS generates automatically.

- **Evidence base:** 29 affected hosts in one wave (Huntress does not say how many organisations), one source
- **Defined by:** same kit
- **Main alternative:** several actors targeted RD Web Access in the same window with different tooling, and Huntress's write-up merged them into one chain. Huntress describes one DLL of one size with one chunked delivery, which makes this unlikely, but with no hash our evidence is Huntress's grouping alone.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Huntress | "a campaign targeting Remote Desktop gateways and Remote Desktop servers"; DLL `m15.dll` | [Huntress, Update #3](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 17:16–19:15, date not stated (probably 2026-12-09) | The wave affects 29 RD Gateway and RD Web Access hosts | Huntress | ✔ observed (victim telemetry) |
| 2026-12-10T04:00Z | Huntress Update #3 (12/9 11pm ET) reports the campaign | Huntress | publication |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Huntress |
| --- | --- | --- |
| Initial access to RD Web Access (Huntress reports the campaign within its NemesIIS coverage but does not state the entry vector) | T1190 Exploit Public-Facing Application | |
| `m15.dll` delivered as small base64 chunks over many sessions and reassembled and decoded on the host | T1105 Ingress Tool Transfer; T1140 Deobfuscate/Decode | ✔ |
| DLL injects into IIS request handling in memory; nothing persists on disk | T1505.004 IIS Components | ✔ (string analysis) |
| Steals the ASP.NET `machineKey`, including auto-generated keys | T1552 Unsecured Credentials | ✔ (string analysis) |
| Use of the stolen keys (for example forged ViewState) | | |

## Infrastructure

_Defanged indicators only._

None reported.

## Indicators and detections

- [indicators.md](../indicators.md): no value carries C-03, so C-03 has no line in its cluster counts. The only indicator, the file name `m15.dll`, is in the set untagged: a match on that short name alone does not tie a host to this activity, so it is a generic value (confidence low, `safe_to_block` no), and its `context` names this activity.
- [detections.md](../detections.md): no entry detects the in-memory stealer. [D-03](../detections.md#d-03-aspnet-machine-key-discovery-from-the-iis-worker-process-creation) and [D-12](../detections.md#d-12-aspnet-auto-generated-machine-key-registry-access-event-4663) cover command-based machine-key searches and do not see code running inside `w3wp.exe`.

## Discrepancies and variants

_Where sources disagree or differ._

None yet.

## Possibly related

_Low-confidence links that do not make the activity a member._

None yet.

## Open questions and intelligence gaps

- **Hash and sample:** Huntress publishes no hash of `m15.dll`, so matching rests on a short file name. Sophos's IOC CSV (2026-12-10) lists SHA-1 `4ca0df84026a98d1b6dd9cd33d95a956d5a6da2b` for a file it calls only `m15.dll`; a file name alone is not an overlap under our cluster rules, so that row is unclustered. A Huntress hash would settle it.
- **Entry vector and delivery:** whether NemesIIS was the entry point, and what the "sessions" carrying the chunks were (HTTP requests, webshell calls), is not reported.
- **Date and scale:** the date of the 17:16–19:15 UTC window and the number of organisations are not stated.
- **Key use:** whether the stolen keys were exfiltrated or used to forge ViewState is not reported.
- **Link to other machine-key theft:** the command-based machine-key searches in Update #5 share the goal but no artifact; Huntress does not link them.

## Sources

- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #3 (2026-12-09, 11pm ET) and IOC table
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (2026-12-10), for the unclustered `m15.dll` hash in Open questions
