# C-12: c05 XMRig installer (45.39.198[.]18)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the c05 mining operation Acronis saw and the `install.ps1` loader incident Huntress reported are probably (likely, 55–80%) one operation run from one server, 45.39.198[.]18. Acronis saw `install.ps1` fetched from that address and later from 198.200.58[.]21, called with `c05 c05[.]45-39-198-18[.]sslip[.]io 443 <victim-ip>_443`; it deploys XMRig into a hidden `C:\ProgramData\.k-<victim-ip>_443` folder and redeploys it every few minutes after quarantine. Huntress reports the same `install.ps1` from 45.39.198[.]18 with the "C2 hostname" c05[.]45-39-198-18[.]sslip[.]io.

The medium grade covers Acronis's c05 activity (dates and server count not given) and Huntress's incident (Update #2, 2026-12-09), tied by one strong overlap: the same download server and the same sslip[.]io name, which embeds its address (infrastructure). The shared file name `install.ps1` is generic and served from that same server, so it is not a second, capability overlap; neither vendor publishes a hash to compare the scripts. Acronis clusters its own c05 activity with high confidence. One operator is not shown: the server and installer tie the activity, and nothing published shows who runs it.

- **Evidence base:** 2 independent observations: Acronis's endpoint telemetry (servers not counted) and Huntress's victim telemetry (Update #2; incidents not counted). Field Effect relays unnamed researchers in wording that matches Huntress's report, very likely the same incident (SAME-EVENT?), so it is not counted. Sophos's IOC CSV lists 45.39.198[.]18, `install.ps1` on it, and `install.ps1` URLs on 198.200.58[.]21 ("From Sophos telemetry"; no date or activity), a further vantage point that may describe the same activity, so it is not counted. Field Effect's own `install.ps1` incident on different infrastructure (156.246.93[.]111, Updates 10 and 11) is possibly related (low) and not counted; its relay of 198.200.58[.]21 as "cryptomining infrastructure" is not an observation.
- **Defined by:** shared infrastructure
- **Main alternative:** Huntress's incident was a different payload served from the same host. Huntress calls `install.ps1` a "loader" with a C2 hostname and does not say it installed a miner; Acronis's reading of the sslip[.]io name as the pool and our reading of Huntress's "C2" as the same thing rest on the shared name, not on Huntress's analysis.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Acronis | c05 ("The c05 operator"; "XMRig, PowerShell installer"; cryptocurrency mining) | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Huntress | No name: "a loader (install.ps1 from 45.39.198[.]18, with C2 hostname c05[.]45-39-198-18[.]sslip[.]io)" | [Huntress, Update #2](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |
| Field Effect | No name: relays unnamed researchers on the same loader (SAME-EVENT? with Huntress); Updates 10 and 11 describe its own `install.ps1` incident from 156.246.93[.]111 and say the `c05` prefix and wildcard DNS "match naming conventions described by Acronis" (possibly related, below) | [Field Effect, Updates 4, 10 and 11](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Sophos | No name: the address and `install.ps1` URLs in its IOC CSV | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| by 2026-12-09T21:00Z | Huntress reports the `install.ps1` loader from 45.39.198[.]18 with C2 host c05[.]45-39-198-18[.]sslip[.]io (Update #2, 12/9 4pm ET) | Huntress | ✔ observed (victim telemetry) |
| 2026-12-09 to 2026-12-10 (not dated more closely) | Acronis's c05 operator fetches `install.ps1` from 45.39.198[.]18 and later from 198.200.58[.]21 and redeploys XMRig after quarantine | Acronis | ✔ observed (endpoint telemetry; window from Acronis's 48-hour scope, our reading) |
| by 2026-12-10 | Field Effect relays researchers on the same loader (Update 4); very likely Huntress's incident | Field Effect (via researchers) | ↪ relayed (SAME-EVENT?: Huntress) |
| 2026-12-10 to 2026-12-11 | Sophos's IOC CSV lists the address and `install.ps1` URLs on both addresses | Sophos | publication ("From Sophos telemetry") |
| 2026-12-11 to 2026-12-14 (not dated more closely) | `w3wp.exe` → `cmd.exe` → PowerShell fetches `install.ps1` from 156.246.93[.]111 (port 8081, then 80); a renamed XMRig staged in `C:\ProgramData\.k-<victim address and port>` with an Edge-update-named task, configured for c05[.]118-193-77-16[.]sslip[.]io:443 and 118.193.77[.]16:2053; no pool connection seen (possibly related, low) | Field Effect | ✔ observed (victim telemetry; Update 10 window, analysis in Update 11) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Acronis | Huntress |
| --- | --- | --- | --- |
| NemesIIS exploitation | T1190 Exploit Public-Facing Application | ✔ | ✔ |
| `install.ps1` fetched from 45.39.198[.]18 (later 198.200.58[.]21) | T1059.001 PowerShell; T1105 Ingress Tool Transfer | ✔ | ✔ (45.39.198[.]18) |
| Called with `c05 c05[.]45-39-198-18[.]sslip[.]io 443 <victim-ip>_443`; XMRig deployed into a hidden `C:\ProgramData\.k-<victim-ip>_443` folder | T1564.001 Hidden Files and Directories; T1496 Resource Hijacking | ✔ | ✔ (the hostname, as C2) |
| Redeployed every few minutes after quarantine | T1496 | ✔ | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 45.39.198[.]18 | payload_host | not stated | by 2026-12-09 (Huntress) | Acronis, Huntress, Field Effect (relayed), Sophos |
| hxxp://45.39.198[.]18/install.ps1 | download_url | same address | by 2026-12-09 | Huntress, Sophos; Acronis (host and file name) |
| 198.200.58[.]21 | payload_host (later source) | not stated | not dated | Acronis; Sophos (bulk list: `install.ps1` on ports 80 and 8081); Field Effect (relayed: "cryptomining infrastructure") |
| c05[.]45-39-198-18[.]sslip[.]io | mining_pool (our reading); Huntress: C2 hostname | sslip[.]io wildcard DNS for 45.39.198[.]18 | by 2026-12-09 | Acronis, Huntress, Field Effect (relayed) |

## Indicators and detections

- [indicators.md](../indicators.md): C-12 medium: 45.39.198[.]18, hxxp://45.39.198[.]18/install.ps1, c05[.]45-39-198-18[.]sslip[.]io (Huntress, Field Effect relayed, Sophos, Acronis), 198.200.58[.]21 and `C:\ProgramData\.k-<any>_443` (Acronis). Untagged and generic: `install.ps1`. Sophos's `install.ps1` URLs on 198.200.58[.]21 and on port 8081 stay in [indicators-bulk.csv](../indicators-bulk.csv).
- C-12 low (possibly related, Field Effect): 156.246.93[.]111, 156.246.93[.]111:8081, hxxp://156.246.93[.]111:8081/install.ps1, hxxp://156.246.93[.]111/install.ps1, 118.193.77[.]16, 118.193.77[.]16:2053, c05[.]118-193-77-16[.]sslip[.]io and `C:\ProgramData\.k-<any>`.
- [detections.md](../detections.md): [D-29](../detections.md#d-29-miner-staged-in-a-k--folder-under-programdata-with-a-matching-edge-update-task-c05) (the `.k-` folder and the Edge-update task whose suffix matches the miner's file name); PowerShell started by the exploit falls under [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (unexpected children of `w3wp.exe`).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Clustering confidence | Acronis | Acronis clusters its c05 activity with high confidence; we grade the link with Huntress's incident medium because the only overlap beyond the shared server is the generic name `install.ps1` | Neither (our grade, not a disagreement about a fact) |
| Role of the sslip[.]io name | Huntress / Acronis | Huntress: "C2 hostname"; Acronis lists it with the two addresses as "installer and pool" | Neither: an XMRig pool is the miner's C2 in effect (our reading) |

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| Field Effect's `install.ps1` incident from 156.246.93[.]111 (2026-12-11 to 2026-12-14): a renamed XMRig in `C:\ProgramData\.k-<victim address and port>`, an Edge-update-named task, pool c05[.]118-193-77-16[.]sslip[.]io:443 and 118.193.77[.]16:2053 | Capability only, on different infrastructure: the same loader name served on ports 8081 and 80 (as Sophos lists for 198.200.58[.]21), the `.k-<address>_<port>` folder, and a `c05` pool name on sslip[.]io that embeds its own address. Field Effect itself says only that the naming "match[es]" Acronis's cluster. Our grade is low because the c05 naming was public (Acronis, 2026-12-10) before this activity, which caps a capability overlap at low; we considered medium, because the installer itself was not published and a copycat would have no reason to adopt it, and leave that to review. No shared address, hash or contact. | low | [Field Effect, Updates 10 and 11](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Open questions and intelligence gaps

- **Dates and scale:** Acronis gives no first-seen time or server count for c05.
- **Huntress's other mining incident:** Huntress's `.bat` XMRig incident (Update #1) publishes no indicator, so it cannot be compared with c05 or with C-06's `b.bat`.
- **Script hashes:** a hash of `install.ps1` from both Huntress's and Acronis's servers would show whether they ran the same installer (a capability overlap that would support a high grade).
- **`persist.ps1`:** Sophos's IOC CSV lists `persist.ps1` on 45.39.198[.]18; no source describes it.
- **Field Effect's 156.246.93[.]111 incident:** a hash of its `install.ps1`, or of the miner, compared with Acronis's c05 installer, or a shared pool or wallet, would show whether it is the same operation (raising the link above low) or a lookalike.

## Sources

- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): Miners competing for the same servers; Indicators of compromise
- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #2 and IOC CSV
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 4 (relayed); Updates 10 and 11 and the IOC table (156.246.93[.]111 activity, possibly related; 198.200.58[.]21 relayed)
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV
