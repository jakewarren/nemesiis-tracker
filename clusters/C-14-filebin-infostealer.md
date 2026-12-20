# C-14: Filebin infostealer (`nemesiis2026`)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the PowerShell scripts Field Effect and Acronis saw downloaded from a Filebin folder named `nemesiis2026` are probably (likely, 55–80%) one operation: an infostealer with remote access, fetched with the user agent `curl/8.5.0`, saved as `C:\Windows\Temp\p.ps1` and run hidden. Acronis analysed the script: a plaintext configuration with C2 144.31.6[.]10:7444 (30-second beacon) and build ID `77eea8ae-…`, modules for browser, wallet, VPN and two-factor data, and a `/commands` endpoint that lets the operator send files to run, which makes it "a stealer with remote access" (Acronis). Acronis saw the downloads from about 22:50 UTC on 2026-12-09, and several servers kept beaconing for more than 16 hours; on the servers it examined it saw no second stage delivered.

The medium grade covers Field Effect's and Acronis's Filebin downloads, tied by one strong overlap: the same attacker-named Filebin folder in the same window (infrastructure). The `p.ps1` path, the `curl/8.5.0` agent and the `hdbnljaf` check sit in the same download command as the Filebin URL in Field Effect's evidence, so they are parameters of that one observation, not a second kind of overlap; Field Effect has not recovered the scripts, so it saw no script behaviour to compare with Acronis's analysis. That no public tool uses the `hdbnljaf` name is our reading. Acronis clusters its own activity with high confidence; we grade medium. Sophos's IOC CSV lists the folder and its scripts. This activity was part of [C-07](C-07-nemesiis-end-toolset.md) until C-07 was retired on 2026-12-14; Field Effect saw the downloads inside the `NEMESIIS-END` wrapper, which Acronis calls a public exploit marker. One operator is not shown.

- **Evidence base:** at least 2 independent observations: Field Effect's victim telemetry (Update 6; the script name "differed on each server"; servers not counted) and Acronis's endpoint telemetry and script analysis (servers not counted). The servers cannot be compared, so some overlap is possible. Sophos's IOC CSV lists the folder and `<x>-NN.ps1` scripts ("From Sophos telemetry"; no date or host count), a further vantage point that may describe the same activity, so it is not counted.
- **Defined by:** shared infrastructure
- **Main alternative:** the Filebin folder is a drop point that more than one operator used, for example a builder's customers. The shared `hdbnljaf` working folder and one build ID make one script build likely, but Acronis analysed one build (`a7692814…`) of eighteen file names, and a builder could reuse names across customers (our reading).

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Acronis | Infostealer cluster ("PowerShell-based infostealer with remote command execution capabilities"; "An infostealer pointed at servers") | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Field Effect | No name: one of four payload delivery methods in Update 6, run in the `NEMESIIS-END` wrapper | [Field Effect, Update 6](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Sophos | No name: the Filebin folder and `<x>-NN.ps1` scripts in its IOC CSV | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| about 2026-12-09T22:50Z | An operator starts downloading scripts from hxxps://filebin[.]net/nemesiis2026/ (eighteen names from `p-01` to `x-51`) with `curl/8.5.0`, saving them as `C:\Windows\Temp\p.ps1` and running them hidden; several servers keep beaconing to 144.31.6[.]10:7444 for more than 16 hours | Acronis | ✔ observed (endpoint telemetry) |
| by 2026-12-10T06:00Z | Field Effect reports the Filebin downloads in the `NEMESIIS-END` wrapper, with files beginning `hdbnljaf` listed 8 seconds later (Update 6; the archived copy of 2026-12-10T15:07Z shows the section) | Field Effect | ✔ observed (victim telemetry) |
| 2026-12-10 | Sophos's IOC CSV lists the folder and its `<x>-NN.ps1` scripts | Sophos | publication ("From Sophos telemetry") |
| 2026-12-10T22:10Z | Acronis publishes its analysis of the script | Acronis | publication |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Field Effect | Acronis | Sophos |
| --- | --- | --- | --- | --- |
| NemesIIS exploitation of the IIS worker | T1190 Exploit Public-Facing Application | ~ (Field Effect's assessment of the vector) | ✔ | |
| Command in the `NEMESIIS-END` output wrapper (`%TEMP%\o`, `%TEMP%\e`) | T1059.003 Windows Command Shell | ✔ | | |
| Filebin script fetched with `iwr -UserAgent 'curl/8.5.0'`, saved to `C:\Windows\Temp\p.ps1` and run hidden | T1102 Web Service; T1105 Ingress Tool Transfer; T1564.003 Hidden Window | ✔ | ✔ | ✔ (folder and `<x>-NN.ps1` names listed) |
| Working folder `hdbnljaf` (Field Effect: files beginning `hdbnljaf` in `C:\Windows\Temp`; Acronis: `%TEMP%\hdbnljaf-<8 hex>`) | T1074.001 Local Data Staging | ✔ | ✔ | |
| Infostealer (`p.ps1` build `a7692814…`): modules for passwords, cookies, autofill, cards, wallets, sessions, VPN and two-factor data, Discord and Roblox; copies itself to `%APPDATA%\Microsoft\Windows\zzWsLgp`, Run value `suFvKXWtWck`; 30-second beacon to 144.31.6[.]10:7444, whose `/commands` endpoint delivers files that it writes as `qufekocw-<8 hex>.<extension>` and runs hidden; stolen data packed as `%TEMP%\hdbllhsmkmp-<8 hex>.zip`; token theft and SilentCleanup UAC bypass, which need administrator rights | T1555.003 Credentials from Web Browsers; T1547.001 Registry Run Keys; T1071.001 Web Protocols; T1105; T1548.002 Bypass UAC | | ✔ (script analysis; no second stage seen delivered) | |
| On one server, the script compiles C# and lists saved Wi-Fi profiles | T1027.004 Compile After Delivery; T1016.002 Wi-Fi Discovery | ✔ | | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| hxxps://filebin[.]net/nemesiis2026 and the scripts in it (`<any>.ps1?download=1`, Field Effect and Acronis; `<x>-NN.ps1`, Sophos) | download_url | Filebin, a public file-sharing service (the folder name is attacker-chosen; emptied within hours) | from about 2026-12-09T22:50Z (Acronis) | Acronis, Field Effect, Sophos |
| 144.31.6[.]10:7444 | c2 (infostealer) | not stated | not reported (beacons for more than 16 hours) | Acronis |

## Indicators and detections

- [indicators.md](../indicators.md): C-14 medium: the Filebin folder and script URLs (Field Effect, Sophos, Acronis), `C:\Windows\Temp\hdbnljaf<any>` (Field Effect) and Acronis's infostealer values (144.31.6[.]10:7444, the `p.ps1` hash, build ID, working, persistence and archive paths, Run value and received-file name); also `C:\Windows\Temp\p.ps1`. Field Effect's IOC table relays 144.31.6[.]10:7444 and the Run value `suFvKXWtWck` from researchers (C-14 medium, very likely Acronis's values). Generic and untagged: filebin[.]net and `curl/8.5.0`.
- [detections.md](../detections.md): [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (unexpected children of `w3wp.exe`, including PowerShell downloads). Field Effect also advises alerting on unexpected requests from IIS servers to filebin[.]net.

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Filebin script names | Field Effect, Sophos, Acronis | Field Effect and Acronis: `<name>.ps1?download=1`, the name differing on each server (Acronis: eighteen names from `p-01` to `x-51`); Sophos: `<x>-NN.ps1` "(different values of x)" | VARIANT (same folder, our reading) |
| Filebin folder spelling | Acronis, Sophos | Acronis writes the folder with a trailing slash (hxxps://filebin[.]net/nemesiis2026/), Sophos without | Neither (same folder; kept as separate rows) |
| `hdbnljaf` location | Field Effect, Acronis | Field Effect: files beginning `hdbnljaf` in `C:\Windows\Temp`; Acronis: the stealer's working folder `%TEMP%\hdbnljaf-<8 hex>` | VARIANT (under `w3wp.exe`, `%TEMP%` is often `C:\Windows\Temp`, our reading) |

## Possibly related

_Low-confidence links that do not make the activity a member._

None. Links made only through the `NEMESIIS-END` output wrapper are not recorded: Acronis calls it a public exploit marker, shared by every user of the exploit, so it is not an articulable overlap with one specific cluster.

## Open questions and intelligence gaps

- **The other builds:** Acronis analysed one build (`a7692814…`); whether the eighteen names hold the same build, and whether any server received a second stage through `/commands`, is not reported.
- **Scale:** neither Field Effect nor Acronis gives a server count.
- **Who ran it:** no source names an operator.

## Sources

- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): An infostealer pointed at servers; Indicators of compromise
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 6 (2026-12-10), Payload delivery, IOC table (as of 2026-12-16)
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), [IOC CSV](https://github.com/sophoslabs/IoCs/blob/90fa8b34351881764ed3fe5c3557f3a609efd8da/NemesIIS_IOCs_Dec2026.csv) (commit of 2026-12-10)
