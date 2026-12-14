# C-07: NEMESIIS-END output-wrapper toolset

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-14

## Bottom line

We assess that the post-exploitation commands Field Effect saw wrapped in one output format are probably (likely, 55–80%) the work of one toolset built for NemesIIS. Each runs through `w3wp.exe` as a `cmd` command that writes output to `%TEMP%\o` and errors to `%TEMP%\e` and ends with `echo NEMESIIS-END>>%TEMP%\o`. The format wraps discovery commands, a configuration-file harvest, labelled Active Directory discovery, a `1.ps1` download from 45.86.68[.]64 that reached multiple organisations within minutes on 2026-12-10, and per-server scripts from a Filebin folder named `nemesiis2026`. Field Effect itself says this "points to a toolset built for NemesIIS that carries an operator from validation through to payload delivery", and also that shared techniques "do not establish that a single threat actor was responsible".

The medium grade covers the activities that carry the `NEMESIIS-END` wrapper, tied by one capability overlap: a wrapper format no other source reports. The `1.ps1` runs also share a host, 45.86.68[.]64, which Huntress's IOC CSV lists with a `1.ps1` hash (`802d0178…`); that listing is a member (medium: same host and file name, no wrapper reported). One operator is not shown.

- **Evidence base:** at least 2 independent observations, all from Field Effect's victim telemetry: the `1.ps1` download at "multiple organizations"; the Filebin script, whose name "differed on each server", adds servers that may overlap with those. The configuration harvest and the Active Directory discovery are not given server counts. Huntress's listing of `1.ps1` (vantage not stated) may be a further sighting of the host.
- **Defined by:** same kit
- **Main alternative:** the wrapper is produced by an AI agent framework or shared automation that several operators run. Field Effect notes that frameworks "such as ARTEX" may let different operators perform nearly identical steps, and Microsoft reports ARTEX in many NemesIIS attacks. The cluster would then describe a common tool, not related operations. Field Effect has not linked the wrapper to ARTEX.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Field Effect | No name: "the same output wrapper, ending in NEMESIIS-END" around discovery, the configuration harvest, Active Directory discovery and two script downloads; "a toolset built for NemesIIS" | [Field Effect, Updates 6 and 9, Attribution](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Huntress | `1.ps1` from 45.86.68[.]64 (IOC CSV, added 2026-12-11, no description) | [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-10, within minutes | Encoded PowerShell in the wrapper tries to download hxxp://45.86.68[.]64/1.ps1 and run it in memory at multiple organisations | Field Effect | ✔ observed (victim telemetry) |
| by 2026-12-10T06:00Z | Field Effect reports the Filebin downloads, the configuration harvest and domain enumeration (Update 6; the archived copy of 2026-12-10T15:07Z shows the wrapper) | Field Effect | ✔ observed (victim telemetry) |
| 2026-12-11 | Huntress adds `1.ps1` from 45.86.68[.]64 (SHA-256 `802d0178…`) to its IOC CSV | Huntress | publication (vantage not stated) |
| by 2026-12-11T23:20Z | Field Effect reports a labelled Active Directory discovery variant in the same wrapper (Update 9) | Field Effect | ✔ observed (victim telemetry) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Field Effect | Huntress |
| --- | --- | --- | --- |
| NemesIIS exploitation of the IIS worker | T1190 Exploit Public-Facing Application | ~ (Field Effect's assessment of the vector) | |
| Commands run through `w3wp.exe` with output in `%TEMP%\o` for read-back, ending `NEMESIIS-END` | T1059.003 Windows Command Shell; T1074.001 Local Data Staging | ✔ | |
| Configuration harvest: `type` of `applicationHost.config`, `administration.config`, `redirection.config`, `metabase.xml`, the .NET `machine.config`, `web.config` and `aspnet.config` (v2.0.50727 and v4.0.30319, 32- and 64-bit) and `C:\inetpub\wwwroot\web.config`, each between `@@<10hex>:<index>:B@@` and `:E@@` markers | T1005 Data from Local System; T1552.001 Credentials In Files | ✔ | |
| Active Directory discovery: `hostname`, `%USERDOMAIN%`, `%USERDNSDOMAIN%`, `whoami`, `whoami /groups` filtered for Domain Admins, `net user /domain`, `net group "Domain Computers" /domain`, sections labelled `~~D~~`, `~~DNS~~`, `~~W~~`, `~~DA~~`, `~~U~~`, `~~C~~`, `~~END~~` | T1033; T1087.002 Domain Account; T1069.002 Domain Groups; T1018 Remote System Discovery | ✔ | |
| `1.ps1` downloaded with `Net.WebClient` and run in memory | T1059.001 PowerShell; T1105 Ingress Tool Transfer | ✔ (attempted) | ✔ (host and hash listed) |
| Filebin script saved to `C:\Windows\Temp\p.ps1` and run hidden; files beginning `hdbnljaf` listed 8 seconds later | T1102 Web Service; T1564.003 Hidden Window | ✔ | |
| On one server, the script compiles C# and lists saved Wi-Fi profiles | T1027.004 Compile After Delivery; T1016.002 Wi-Fi Discovery | ✔ | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 45.86.68[.]64 | payload_host | not stated | 2026-12-10 (first reported 2026-12-10) | Field Effect, Huntress |
| hxxp://45.86.68[.]64/1.ps1 | download_url | same host | 2026-12-10 | Field Effect |
| hxxps://filebin[.]net/nemesiis2026/`<name>`.ps1?download=1 | download_url | Filebin, a public file-sharing service (the folder name is attacker-chosen; emptied within hours) | not reported (first reported 2026-12-10) | Field Effect |

## Indicators and detections

- [indicators.md](../indicators.md): 45.86.68[.]64, the `1.ps1` URL and Huntress's `1.ps1` hash, the Filebin folder URL, `C:\Windows\Temp\p.ps1` and `C:\Windows\Temp\hdbnljaf<any>` are C-07 medium. filebin[.]net is generic and untagged.
- [detections.md](../detections.md): [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (the `NEMESIIS-END`, `@@…:B@@` and `~~DA~~` strings, domain discovery and decoded PowerShell downloads under `w3wp.exe`).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Marker spelling | Field Effect | The commands end `NEMESIIS-END`; the Q&A also lists a lower-case `nemesiis-end` marker without saying where it was seen | VARIANT |
| Context of `1.ps1` | Huntress | Huntress added `1.ps1` to its IOC CSV in the same update as the unrelated `nms_stage.exe` values, with no description | VARIANT (we do not tie `nms_stage.exe` to this cluster) |

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| The `ENDNMSS` web shell toolset ([C-08](C-08-endnmss-webshell-toolset.md)) | Both write command output to `%TEMP%\o` and errors to `%TEMP%\e`; the end marker differs, and Field Effect reads the different markers as "consistent with more than one toolset in use". Single-letter output file names are too common to tie the two | low | [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Open questions and intelligence gaps

- **What `1.ps1` does:** it ran in memory and Field Effect has not recovered it; Huntress lists its hash (`802d0178…`) without a description.
- **The Filebin scripts:** the folder was emptied within hours and Field Effect has not recovered them; whether `hdbnljaf` files are their output is Field Effect's reading.
- **Scale:** the number of servers per activity is not given beyond "multiple organizations" for `1.ps1`.
- **Who wrote the wrapper:** whether an AI framework such as ARTEX produces it is not established.

## Sources

- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 6 (2026-12-10), Update 9 (2026-12-11), Payload delivery, Configuration harvest, Hands-on reconnaissance and domain discovery, Attribution, IOC table
- [Huntress IOC CSV](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) ([commit 7883a51 and later](https://github.com/huntresslabs/threat-intel/tree/main/2026/2026-12)) for the `1.ps1` hash
