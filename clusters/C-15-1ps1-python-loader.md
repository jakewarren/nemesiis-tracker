# C-15: `1.ps1` loader (45.86.68[.]64)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the `1.ps1` downloads from 45.86.68[.]64 that Field Effect saw and the `1.ps1` listings in Huntress's and Sophos's IOC CSVs probably (likely, 55–80%) describe one delivery operation. Field Effect saw encoded PowerShell try to download hxxp://45.86.68[.]64/1.ps1 and run it in memory at multiple organisations within minutes on 2026-12-10; Sophos's IOC CSV lists the same URL with a SHA-1 and a Python second stage it fetched, carrying a build ID, an Ethereum contract and an ETH wallet; Huntress's lists a `1.ps1` from the same host with a SHA-256.

The medium grade covers those three reports, tied by one strong overlap: the same download host and file name (infrastructure). The hashes are of different types and cannot be compared. This activity was part of [C-07](C-07-nemesiis-end-toolset.md) until C-07 was retired on 2026-12-14; Field Effect saw the download inside the `NEMESIIS-END` wrapper, which Acronis calls a public exploit marker. One operator is not shown.

- **Evidence base:** 1 independent observation: Field Effect's victim telemetry ("multiple organizations"; not counted further). Huntress's IOC listing (vantage not stated) and Sophos's IOC listing ("From Sophos telemetry"; no date or host count) may be further sightings and are not counted.
- **Defined by:** shared infrastructure
- **Main alternative:** 45.86.68[.]64 served different `1.ps1` files to different operators; Huntress's SHA-256 and Sophos's SHA-1 cannot show whether they are one file.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Field Effect | No name: one of four payload delivery methods in Update 6, run in the `NEMESIIS-END` wrapper | [Field Effect, Update 6](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Sophos | No name: `1.ps1` and its Python second stage in its IOC CSV | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |
| Huntress | No name: `1.ps1` from 45.86.68[.]64 (IOC CSV, added 2026-12-11, no description) | [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-10, within minutes | Encoded PowerShell in the `NEMESIIS-END` wrapper tries to download hxxp://45.86.68[.]64/1.ps1 and run it in memory at multiple organisations | Field Effect | ✔ observed (victim telemetry) |
| 2026-12-10 | Sophos's IOC CSV lists the `1.ps1` URL with a hash and its Python second stage | Sophos | publication ("From Sophos telemetry") |
| 2026-12-11 | Huntress adds `1.ps1` from 45.86.68[.]64 (SHA-256 `802d0178…`) to its IOC CSV | Huntress | publication (vantage not stated) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Field Effect | Sophos | Huntress |
| --- | --- | --- | --- | --- |
| NemesIIS exploitation of the IIS worker | T1190 Exploit Public-Facing Application | ~ (Field Effect's assessment of the vector) | | |
| Command in the `NEMESIIS-END` output wrapper (`%TEMP%\o`, `%TEMP%\e`) | T1059.003 Windows Command Shell | ✔ | | |
| `1.ps1` downloaded with `Net.WebClient` and run in memory | T1059.001 PowerShell; T1105 Ingress Tool Transfer | ✔ (attempted) | ✔ (URL and hash listed) | ✔ (host and hash listed) |
| `1.ps1` fetches a Python second stage carrying a build ID, an Ethereum contract and an ETH wallet | T1059.006 Python; T1102.001 Dead Drop Resolver (our reading, not stated) | | ✔ (IOC CSV) | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 45.86.68[.]64 | payload_host | not stated | 2026-12-10 (first reported 2026-12-10) | Field Effect, Huntress, Sophos |
| hxxp://45.86.68[.]64/1.ps1 | download_url | same host | 2026-12-10 | Field Effect, Sophos |

## Indicators and detections

- [indicators.md](../indicators.md): C-15 medium: 45.86.68[.]64, the `1.ps1` URL and the `1.ps1` hashes from Huntress (SHA-256 `802d0178…`) and Sophos (SHA-1 `2dcf95bc…`); the Python second stage (`e4df7b41…`), its build ID, Ethereum contract and ETH wallet (these four also carry `ALSO-LINKED: C-02 low`). Field Effect's relayed `EdgeComponentStaging` row (Blackpoint Cyber) is C-02 medium with `ALSO-LINKED: C-15 low`.
- [detections.md](../detections.md): [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (decoded PowerShell downloads under `w3wp.exe`); [D-05](../detections.md#d-05-encoded-powershell-launches-an-embedded-python-from-edgecomponentstaging-etherhiding-backdoor) covers C-02's Python launch, which is not shown for this second stage.

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| `1.ps1` hashes | Huntress, Sophos | Huntress gives a SHA-256, Sophos a SHA-1 for the same URL; the types differ, so the files cannot be compared | Neither (not comparable) |
| Context of `1.ps1` | Huntress | Huntress added `1.ps1` to its IOC CSV in the same update as the unrelated `nms_stage.exe` values, with no description | VARIANT (we do not tie `nms_stage.exe` to this cluster) |

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| The EtherHiding Python backdoor ([C-02](C-02-etherhiding-python-backdoor.md)) | `1.ps1`'s Python second stage carries an Ethereum contract and wallet; Huntress's C-02 backdoor is Python that reads its C2 from an Ethereum smart contract. Huntress publishes no contract, hash or delivery URL. Field Effect (Update 10) relays Blackpoint Cyber: `1.ps1` delivered XMRig and a Python backdoor staged in `EdgeComponentStaging`, with Edge-update-themed persistence, which are Huntress's C-02 folder name and persistence theme. Unique-artifact overlap, but second-hand from an unprocessed report with nothing to compare by hash; low until Blackpoint's report is processed | low | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (via Blackpoint Cyber) |

Links made only through the `NEMESIIS-END` output wrapper are not recorded: Acronis calls it a public exploit marker, shared by every user of the exploit, so it is not an articulable overlap with one specific cluster.

## Open questions and intelligence gaps

- **What `1.ps1` does:** it ran in memory and Field Effect has not recovered it; Huntress and Sophos list hashes without a description. Sophos's note says it fetches a Python second stage, whose contract and wallet roles are not stated. Blackpoint Cyber, relayed by Field Effect, says it delivered XMRig and the Python backdoor into `EdgeComponentStaging`; Blackpoint's report has not been processed, and no miner hash, pool or wallet from it is in the tracker.
- **Scale:** "multiple organizations" is the only count.

## Sources

- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 6 (2026-12-10), Update 10 (2026-12-14, relaying [Blackpoint Cyber](https://blackpointcyber.com/blog/nemesiis-exploitation-attempts-and-asp-net-machine-key-target/), not processed), Payload delivery, IOC table
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), [IOC CSV](https://github.com/sophoslabs/IoCs/blob/90fa8b34351881764ed3fe5c3557f3a609efd8da/NemesIIS_IOCs_Dec2026.csv) (commits of 2026-12-10 and 2026-12-11)
- [Huntress IOC CSV](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) ([commit 7883a51 and later](https://github.com/huntresslabs/threat-intel/tree/main/2026/2026-12)) for the `1.ps1` hash
- [Acronis TRU: NemesIIS, 48 hours in](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10), for the marker's origin
