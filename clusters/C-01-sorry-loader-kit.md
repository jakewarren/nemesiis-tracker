# C-01: Sorry ransomware loader kit

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-13

## Bottom line

Huntress observed `.sorry` ransomware deployed shortly after NemesIIS exploitation in a limited number of incidents from 2026-12-12, all so far on Windows Server 2012 R2 hosts that it had isolated and that were later returned to service. Across multiple incidents the same loader kit ran: a one-shot scheduled task dressed as a Microsoft Device Health task (`\Microsoft\Windows\DeviceHealth\D<10hex>`) starts `MSBuild.exe` as SYSTEM on `C:\ProgramData\DeviceHealth_<10hex>\project.xml`, which AES-decrypts the .NET encryptor `FileEncryptor20.dll` and runs it in memory. We assess that the Update #8 incidents in which Huntress saw this loader probably (likely, 55–80%) used one kit; that medium grade covers those incidents and the values from the one sample Huntress analysed. One operator is not shown: the qTox ID and the beacon address 198.211.104[.]54 come from that one sample, and even a contact that recurred would show one operation or brand, not one operator. Huntress names no actor, and "Sorry" names the file extension, not an actor.

- **Evidence base:** at least 2 independent observations of the kit (Huntress: "multiple incidents"; count, and whether they are distinct organisations, not stated). The qTox ID, AES key, IV and beacon address all come from one analysed sample (`payload.dat`), so they add one observation, not several. One source.
- **Defined by:** same kit
- **Main alternative:** Sorry runs as an affiliate or RaaS-style operation, in which several operators deploy the same kit and share the contact, so the cluster is a brand rather than one group; nothing reported rules this out. A lesser alternative is that the incidents used different but similar loaders built from common public techniques (MSBuild inline tasks, scheduled tasks dressed as Microsoft components), which the identical folder, task and marker naming makes unlikely.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Huntress | No family or actor name: ransomware that gives files the `.sorry` extension; loader `project.xml`, encryptor `FileEncryptor20.dll` (namespace `WindowsUpgrade`, class `Upgrade`) | [Huntress, Update #8](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-12 | Huntress begins to see ransomware deployed as part of NemesIIS exploitation, on Windows Server 2012 R2 hosts that it had isolated and that were later returned to service | Huntress | ✔ observed (victim telemetry) |
| 2026-12-12T16:40Z | Huntress Update #8 (12/12 11:40 AM ET) publishes the loader and encryptor analysis and IOCs | Huntress | publication |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Huntress |
| --- | --- | --- |
| NemesIIS exploitation of the IIS worker shortly before the ransomware | T1190 Exploit Public-Facing Application | ✔ |
| Delivery of `payload.dat` to the host | | |
| Code in the IIS worker writes the staging record `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (work folder, marker, `admin=False`, the `schtasks.exe /Create` command) | | ✔ |
| Scheduled task `\Microsoft\Windows\DeviceHealth\D<10hex>` registered from `task.xml` with `schtasks.exe /Create /XML`: author Microsoft, hidden, fires on registration, principal SYSTEM | T1053.005 Scheduled Task; T1036.004 Masquerade Task or Service | ✔ |
| `MSBuild.exe` runs `project.xml` as SYSTEM; a `CodeTaskFactory` inline task compiles C# (`csc.exe`, `cvtres.exe`) | T1127.001 MSBuild | ✔ |
| Loader gate (administrator or `\SYSTEM`), AES-256 decryption, `Assembly.Load` of the encryptor in memory | T1140 Deobfuscate/Decode; T1620 Reflective Code Loading | ✔ (sample analysis) |
| Marker file `C:\ProgramData\DeviceHealth_marker_<10hex>.txt` records the user and payload status | | ✔ (sample analysis) |
| Stops SQL Server and MySQL services | T1489 Service Stop | ✔ |
| Checks whether the server is joined to a Windows domain | T1082 System Information Discovery | ✔ |
| Encrypts files (`.sorry`), writes `README.md` notes with a qTox contact | T1486 Data Encrypted for Impact | ✔ |
| Beacon to 198.211.104[.]54: raw HTTP `GET /favicon.ico`, spoofed Host `google[.]com`, User-Agent beginning `Chrome-` | T1071.001 Web Protocols | ✔ (sample analysis); that host data or key material rides in the User-Agent is ~ (the Huntress analyst's own inference) |
| Deletes `payload.dat`, `project.xml`, `task.xml`, the task and the staging folder | T1070.004 File Deletion; T1070.009 Clear Persistence | ✔ |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 198.211.104[.]54 | c2 (encryptor beacon target; port not recovered) | Not stated by Huntress; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13) | 2026-12-12 (sample from incidents that began that day) | Huntress |

## Indicators and detections

- [indicators.md](../indicators.md): 28 distinct values carry C-01, among them the task and folder patterns `\Microsoft\Windows\DeviceHealth\D<10hex>` and `C:\ProgramData\DeviceHealth_<10hex>\project.xml`, the staging record `C:\Windows\Temp\nemesis_url-main_<PID>.txt`, the hashes of `payload.dat`, `project.xml` and `FileEncryptor20.dll`, the loader AES key and IV, mutex `Global\WinSingle`, the qTox ID and 198.211.104[.]54. Four generic values from this activity are in the indicator set without the C-01 tag, because they occur legitimately on their own: `net stop MSSQLSERVER`, the `wmic.exe` SQL Server stop command, the ransom note name `README.md` and the spoofed Host google[.]com.
- [detections.md](../detections.md): [D-04](../detections.md#d-04-device-health-scheduled-task-runs-msbuild-as-system-then-stops-databases-sorry-loader) (task, MSBuild and service stops), [D-07](../detections.md#d-07-sorry-loader-staging-files-and-encryption-artifacts) (staging files and encryption artifacts), [D-09](../detections.md#d-09-sorry-encryptor-beacon-with-a-spoofed-google-host-header) (beacon, derived and untested), [D-13](../detections.md#d-13-product-and-waf-coverage-named-by-huntress) (Huntress Ransomware Canaries).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Were the `project.xml` contents recovered? | Huntress | The IOC table says the contents of the on-disk `project.xml` were not recovered; Update #8 analyses a copy unpacked from `payload.dat` and gives its hashes. Both can be true: the loader deletes the on-disk file after use | VARIANT (two copies of one file, not two exclusive claims) |

## Possibly related

_Low-confidence links that do not make the activity a member._

None yet.

## Open questions and intelligence gaps

- **One operator or one kit?** Do the qTox ID, the loader AES key and 198.211.104[.]54 recur across Huntress's incidents? A shared contact or key would be an operator-kind overlap and, with the kit, would support high confidence in one operation; it would still not show one operator, because affiliates of one brand share contacts. Hands-on tradecraft beyond the kit, or infrastructure exclusive to these intrusions, would be needed for `same operator`. Resolved by other incidents' samples or another source's reporting.
- **How was SYSTEM obtained?** Huntress says creating the task needs administrative rights, yet the staging record shows `admin=False`. The privilege path (an application pool running as SYSTEM, a privilege-escalation tool, or something else) is not reported.
- **Delivery:** how `payload.dat` reached the host (download URL, webshell or the exploit itself) is not reported.
- **Scale:** the number of incidents, organisations and hosts, and the time from exploitation to encryption, are not reported.
- **Beacon:** the port and what the User-Agent carries are not recovered.
- **Family:** whether the encryptor matches a known ransomware family is not reported.

## Sources

- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #8 (2026-12-12) and IOC table
