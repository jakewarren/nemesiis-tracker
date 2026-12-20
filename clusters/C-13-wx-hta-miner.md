# C-13: wx HTA miner (2.57.122[.]129)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the wx mining activity Acronis saw from 11:20 UTC on 2026-12-10 is probably (likely, 55–80%) one operation run from one server, 2.57.122[.]129, which Acronis lists as serving the HTA dropper, scripts, the miner and the pool on several ports. The operator runs `mshta hxxp://2.57.122[.]129:9099/inst<digits>.hta`; the HTA writes a batch supervisor that relaunches XMRig, saved as `C:\ProgramData\b\wx.exe` with the rig ID `nz-%COMPUTERNAME%`, every 20 seconds, and a comment in the operator's PowerShell poller says it is built to survive IIS app-pool recycles. On some servers the quarantine-and-redeploy loop ran more than a thousand times in under four hours.

The medium grade covers Acronis's wx activity only. Its servers share the same server (infrastructure) and the same HTA, supervisor, miner path and rig ID (capability), but all of it comes from one vantage point, Acronis's endpoint telemetry, so it counts as one independent observation and one strong overlap, not two. Acronis clusters it with high confidence; we grade it medium until a second vantage point describes the activity. One operator is not shown: the server and kit tie the activity, and nothing published shows who runs it.

- **Evidence base:** 1 independent observation: Acronis's endpoint telemetry (servers not counted). Sophos's IOC CSV lists about 50 URLs on 2.57.122[.]129 (HTA files on ports 8080 and 9099 including the same `inst<digits>.hta` pattern, `w.exe`, `dl.ps1`, `p.ps1`, and `/p/installed/<name>` paths that end in what look like server names) without describing them ("From Sophos telemetry"; no date or activity). They stay in [indicators-bulk.csv](../indicators-bulk.csv), are not counted, and may describe the same activity.
- **Defined by:** shared infrastructure
- **Main alternative:** 2.57.122[.]129 is a server several miners rent or share. Sophos's listings hold more file names than Acronis describes (`p<digits>.hta` on port 8080, `w.exe`), which fits one operator with more than one script, or more than one tenant (our reading).

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Acronis | wx ("The wx operator"; "XMRig, HTA dropper, batch supervisor"; cryptocurrency mining) | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Sophos | No name: URLs on 2.57.122[.]129 in its IOC CSV (bulk list) | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-10T11:20Z | The wx operator becomes active: `mshta` fetches `inst<digits>.hta` from 2.57.122[.]129:9099 | Acronis | ✔ observed (endpoint telemetry) |
| 2026-12-10 | On some servers the quarantine-and-redeploy loop runs more than a thousand times in under four hours | Acronis | ✔ observed |
| 2026-12-10 to 2026-12-11 | Sophos's IOC CSV lists about 50 URLs on the address | Sophos | publication ("From Sophos telemetry") |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Acronis |
| --- | --- | --- |
| NemesIIS exploitation | T1190 Exploit Public-Facing Application | ✔ |
| `mshta hxxp://2.57.122[.]129:9099/inst<digits>.hta` | T1218.005 Mshta | ✔ |
| HTA writes a batch supervisor that relaunches XMRig (`C:\ProgramData\b\wx.exe`, rig ID `nz-%COMPUTERNAME%`) every 20 seconds; a PowerShell poller built to survive app-pool recycles | T1059.003 Windows Command Shell; T1059.001 PowerShell; T1496 Resource Hijacking | ✔ |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 2.57.122[.]129 (ports 9099, 8080, 2052, 2082, 2086, 2095, 8880) | payload_host; mining_pool ("HTA, scripts, miner and pool") | not stated | from 2026-12-10T11:20Z | Acronis; Sophos (bulk list) |
| hxxp://2.57.122[.]129:9099/inst<digits>.hta | download_url | same address | from 2026-12-10T11:20Z | Acronis; Sophos (bulk list) |

## Indicators and detections

- [indicators.md](../indicators.md): C-13 medium: 2.57.122[.]129, the `inst<digits>.hta` URL, `C:\ProgramData\b\wx.exe`, the `wx.exe` hash (a build of public XMRig) and the rig ID `nz-%COMPUTERNAME%`. Sophos's URLs on the address are in [indicators-bulk.csv](../indicators-bulk.csv). Field Effect's IOC table relays 2.57.122[.]129 as "cryptomining infrastructure reported by researchers" (C-13 medium).
- [detections.md](../detections.md): no entry specific to this cluster; the `mshta` child of the exploit falls under [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (unexpected children of `w3wp.exe`).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Clustering confidence | Acronis | Acronis clusters the wx activity with high confidence; we grade it medium because all of its evidence comes from Acronis's own telemetry (one vantage point) | Neither (our grade, not a disagreement about a fact) |

## Possibly related

_Low-confidence links that do not make the activity a member._

None.

## Open questions and intelligence gaps

- **Scale:** Acronis gives no server count.
- **A second vantage point:** another vendor describing the wx HTA, supervisor or rig ID from its own telemetry would support a high grade.
- **Sophos's other files:** what `p<digits>.hta`, `w.exe`, `dl.ps1`, `p.ps1` and the `/p/installed/<name>` check-ins on the same address are is not described by any source.

## Sources

- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): Miners competing for the same servers; Indicators of compromise
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (bulk list)
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), IOC table as of 2026-12-16 (relay of researchers only)
