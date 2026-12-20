# C-18: NemesIIS Autohunt self-spreading worm (x[.]trustx[.]cc)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the self-spreading worm ESET reported on 2026-12-14, which its authors named NemesIIS Autohunt, is probably (likely, 55–80%) one tool run from one set of distribution and reporting hosts. It picks a country at random, downloads that country's address ranges from IPdeny, scans random /16 blocks on ports 80 and 443 with 512 threads, and exploits the IIS and ASP.NET hosts it finds. Each infected server fetches the binary from i[.]jiancai008[.]com, i[.]zhzy999[.]net or x[.]trustx[.]cc under `/sys/iis.exe` and reports to x[.]trustx[.]cc/iispost.php. Everything here is relayed by Field Effect from ESET and Microsoft, neither of which is processed. Because the worm picks targets at random, a hit says nothing about who was targeted.

The medium grade covers the worm as ESET describes it: its binaries `sihosts.exe` and `iis.exe` (two SHA-1 values), the four distribution hosts and the reporting endpoint. It also covers the loader names `iisadmin.exe.exe` and `iisadmin.exe` and the SYSTEM tasks `WinDefUpd` and `WinDefUpdBoot`, which Microsoft attributes to the same worm. The tie is the tool and its own distribution and reporting infrastructure in one analysis, ESET's. That makes it one observation and one strong overlap, graded medium as for [C-13](C-13-wx-hta-miner.md) and [C-17](C-17-nms-japan-sweep-operator.md), and it rests on a relay. One operator is not shown: the reporting endpoint ties infections to one back end, and nothing published shows who runs it.

- **Evidence base:** 1 independent observation that publishes values: ESET's analysis of the worm, relayed by Field Effect (Update 11 and IOC table). Microsoft says it confirmed the worm and adds loader names, tasks and Defender exclusions (Field Effect, Update 12). Field Effect says its honeypot sensors received activity matching the worm. Neither publishes a value that is also in ESET's list, so they are not counted; they would make 3 if they are independent sightings.
- **Defined by:** shared infrastructure (the distribution hosts and the reporting endpoint)
- **Main alternative:** the worm's code is reused by more than one operator, each with its own hosts, so the infrastructure ties only the build ESET analysed. Microsoft's loader names could then belong to another build. A second alternative is that ESET's hosts are compromised third-party servers rather than the operator's own; their hosting is not reported.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| ESET (relayed by Field Effect; not processed) | NemesIIS Autohunt, "named ... by its authors"; a self-spreading worm | [ESET's X post](https://x.com/ESETresearch/status/2132531261348487376), via [Field Effect, Update 11](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Microsoft (relayed by Field Effect; not processed) | "the self-propagating worm", with "loader and worm components" | [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/), via [Field Effect, Update 12](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Field Effect | "a self-spreading worm", "a further distinct toolset" | [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-14 | ESET reports the worm and its indicators | ESET, via Field Effect | ↪ relayed (publication) |
| 2026-12-15 | Field Effect Update 11 relays ESET and says its honeypot sensors received activity matching the worm (dates and counts not given) | Field Effect | ✔ observed (honeypot sensors; no values) |
| 2026-12-16 | Field Effect Update 12 relays Microsoft's confirmation of the worm, with loader names, SYSTEM tasks and Defender exclusions (the date of Microsoft's update is not given) | Microsoft, via Field Effect | ↪ relayed (publication) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | ESET (via Field Effect) | Microsoft (via Field Effect) | Field Effect |
| --- | --- | --- | --- | --- |
| Pick a country at random (a preferred list of 34 or a broader list of 74), download its address ranges from IPdeny (`ip.txt`) | T1595.001 Scanning IP Blocks | ↪ | | |
| Scan a random /16 on ports 80 and 443 with 512 threads, fingerprint IIS and ASP.NET hosts, record results in `check.txt` | T1595.002 Vulnerability Scanning | ↪ | | ✔ (honeypot sensors, "activity matching") |
| Exploit NemesIIS on the hosts that pass | T1190 Exploit Public-Facing Application | ↪ | ↪ | ✔ (honeypot sensors) |
| Download the next stage from the distribution hosts (`/sys/iis.exe`); invocation parameters `payload=` and `dir=`; PowerShell, with `certutil` as fallback; other researchers add WMI-started downloads | T1105 Ingress Tool Transfer; T1047 Windows Management Instrumentation | ↪ (downloader for an additional stage) | ↪ (propagation methods) | |
| Loader names `iisadmin.exe.exe`, `iisadmin.exe`, `dll.exe`; `dllhost.exe` run outside System32; binary `sihosts.exe` one letter off `sihost.exe` | T1036.005 Match Legitimate Resource Name or Location | ↪ (`sihosts.exe`) | ↪ (loader names, `dllhost.exe`) | |
| SYSTEM tasks `WinDefUpd` (every 30 minutes) and `WinDefUpdBoot` (at logon) that re-run the download step | T1053.005 Scheduled Task | | ↪ | |
| Microsoft Defender Antivirus exclusions for the loader's own paths and processes | T1562.001 Disable or Modify Tools | | ↪ | |
| Report the infection to x[.]trustx[.]cc/iispost.php | T1071.001 Web Protocols | ↪ | | |
| The infected server scans and exploits new victims | T1190 Exploit Public-Facing Application (from the victim, our reading of "self-spreading") | ↪ | ↪ | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| i[.]jiancai008[.]com (`/sys/iis.exe`) | payload_host | not stated | not reported (first reported 2026-12-14) | ESET, via Field Effect |
| ftp[.]jiancai008[.]com | payload_host (listed with the distribution hosts; no path or protocol) | not stated | not reported | ESET, via Field Effect |
| i[.]zhzy999[.]net (`/sys/iis.exe`) | payload_host | not stated | not reported | ESET, via Field Effect |
| x[.]trustx[.]cc (`/sys/iis.exe`, `/iispost.php`) | payload_host; c2 (infection reporting) | not stated | not reported | ESET, via Field Effect |

IPdeny is a legitimate public service the worm downloads address lists from; it is not attacker infrastructure.

## Indicators and detections

- [indicators.md](../indicators.md): C-18 medium: `sihosts.exe`, the two SHA-1 values, the four hosts (Field Effect via ESET), and `iisadmin.exe.exe`, `iisadmin.exe`, `WinDefUpd` and `WinDefUpdBoot` (Field Effect via Microsoft). Generic and untagged: `iis.exe`, `dll.exe`, `ip.txt` and `check.txt`; their context names this cluster. The URL x[.]trustx[.]cc/iispost.php is given without a scheme, so it is recorded as its host.
- [detections.md](../detections.md): [D-28](../detections.md#d-28-self-spreading-worm-on-an-iis-server-nemesiis-autohunt) (process names, the `payload=` and `dir=` parameters, the tasks, Defender exclusions, `dllhost.exe` outside System32, IPdeny followed by /16 scanning).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| File names | ESET / Microsoft (both via Field Effect) | ESET: `sihosts.exe` and `iis.exe`; Microsoft: loader names `iisadmin.exe.exe`, `iisadmin.exe` and `dll.exe`, and a `dllhost.exe` outside System32 | VARIANT (different components, or a renamed build; Field Effect does not say which) |

## Possibly related

_Low-confidence links that do not make the activity a member._

None.

## Open questions and intelligence gaps

- **Primary reports:** ESET's thread and Microsoft's worm update are not processed. They may give hashes for Microsoft's loader names, the C2 protocol, the 34- and 74-country lists and dates of first activity.
- **Trend Micro's breach:** Field Effect relays Trend Micro's disclosure (2026-12-15) of a NemesIIS compromise of one of its IIS servers without tying it to the worm. The address of the article Field Effect links (Help Net Security) contains "autohunt-worm", so the article may make that tie; it is not processed (see [clusters/README.md](README.md#unclustered-activity)).
- **Who runs it:** no vendor names an actor. ESET reports progress messages in Simplified Chinese, which is not attribution.
- **Hosting of the distribution hosts:** not reported; whether they are the operator's own servers or compromised sites is unknown.
- **Field Effect's honeypot sightings:** dates, source addresses and counts are not given, so they cannot be compared with ESET's indicators.

## Sources

- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 11 (2026-12-15, relaying ESET), Update 12 (2026-12-16, relaying Microsoft) and IOC table (as of 2026-12-16)
- [ESET Research on X](https://x.com/ESETresearch/status/2132531261348487376) (2026-12-14), relayed by Field Effect; not processed
- [Microsoft: Critical ASP.NET and IIS vulnerabilities](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/), worm update relayed by Field Effect; the update is not processed
