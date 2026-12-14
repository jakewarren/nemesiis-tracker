# C-01: Sorry ransomware loader kit

**Cluster confidence:** high · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-14

## Bottom line

We assess with high confidence that Unit 42's Exchange intrusions and the Huntress intrusion whose sample Huntress analysed belong to one extortion operation deploying `.sorry` ransomware through NemesIIS: Unit 42's own IOC table and network capture show the same qTox contact and the same payload and beacon server, 198.211.104[.]54, that Huntress recovered from its sample. Huntress's other incidents, tied only by the kit, are probable members (medium). One operator is not shown: a shared contact and server show one operation or brand, not one set of people.

The high grade covers those intrusions and the values tied to the contact and server. Huntress's other Update #8 incidents (for example task `D4fa56c1087`) stay medium because whether their samples carry the same contact and server is not reported.

Two vendors observed `.sorry` ransomware deployed through NemesIIS from 2026-12-12. Huntress saw it in multiple incidents on customer Windows Server 2012 R2 hosts and analysed one sample (`payload.dat`). Unit 42 saw it on an Exchange server on 2026-12-12 and on its unpatched honeypot Exchange server on 2026-12-13, after a restore; that both were the honeypot is our reading of "encrypted the server again". Both describe the same loader kit (a `\Microsoft\Windows\DeviceHealth\D…` task, a `C:\ProgramData\DeviceHealth_<10hex>\project.xml` MSBuild inline task, the in-memory encryptor `FileEncryptor20`). Unit 42 says the extension and ransom note match the Sorry ransomware family, which emerged in 2026; neither vendor names an actor for this activity, and "Sorry" names a malware family, not an actor.

- **Evidence base:** at least 3 independent observations of the kit from two vendors: Huntress at least 2 ("multiple incidents"; count, and whether they are distinct organisations, not stated) and Unit 42 1 (one Exchange server encrypted twice, which counts once; 2 if the 2026-12-12 server was not the honeypot). The contact-and-server link rests on 2 of them: the Huntress sample, whose qTox ID, AES key, IV and beacon address are one observation, and Unit 42's intrusion. Unit 42's IOC table, published about 6 hours after Huntress Update #8, is first-hand (its own ransom-note hash and captured exploit requests), not a relay of Huntress, so the match is not circular.
- **Defined by:** shared infrastructure
- **Main alternative:** Sorry is an affiliate or RaaS-style brand: the qTox contact and the payload and beacon server belong to the brand, and different affiliates ran the Huntress and Unit 42 intrusions. Nothing reported rules this out, which is why the cluster claims one operation, not one operator. A lesser alternative is that the incidents used different but similar loaders built from common public techniques (MSBuild inline tasks, scheduled tasks dressed as Microsoft components), which the identical folder, task and marker naming makes unlikely.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Huntress | No family or actor name: ransomware that gives files the `.sorry` extension; loader `project.xml`, encryptor `FileEncryptor20.dll` (namespace `WindowsUpgrade`, class `Upgrade`) | [Huntress, Update #8](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |
| Unit 42 | "Sorry ransomware" and "the Sorry operator": the `.sorry` extension and ransom note "match the Sorry ransomware family, which emerged in 2026"; loader `single_any`, encryptor `FileEncryptor20`, payload `data.js` | [Unit 42, updates of 2026-12-12 and 2026-12-13](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) |

## Timeline (UTC)

_Dated events in time order. Times marked "(Figure N, image-read)" are read from Unit 42's Figures 1 and 2, which state UTC; they are not in Unit 42's text._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-12 | Huntress begins to see ransomware deployed as part of NemesIIS exploitation, on Windows Server 2012 R2 hosts that it had isolated and that were later returned to service | Huntress | ✔ observed (victim telemetry) |
| 2026-12-12T04:30:05Z (Figure 1, image-read) | First exploit request to an Exchange server (Figure 1: "Victim: Exchange Server (IIS)"), from 168.144.137[.]247: 57 requests in 24 seconds, encryption from 04:30:11Z to 05:22:20Z, Exchange web services down by 05:33:08Z (all Figure 1, image-read). Unit 42's text dates the attack 2026-12-12 and lists 168.144.137[.]247 as its exploit source | Unit 42 | ✔ observed (that the server is Unit 42's honeypot is our reading of "encrypted the server again") |
| 2026-12-12T16:40Z | Huntress Update #8 (12/12 11:40 AM ET) publishes the loader and encryptor analysis and IOCs | Huntress | publication |
| 2026-12-12T19:34Z (Figure 2, image-read) | An unrelated "nms" attack locks the exploit path on Unit 42's honeypot by renaming the WinSxS `default.aspx` pages (see [clusters/README.md](README.md#unclustered-activity)) | Unit 42 | ✔ observed (honeypot) |
| 2026-12-12T22:48Z | Unit 42 update (2:48 p.m. PT), about 6 hours after Huntress Update #8, publishes the Sorry chain and its own first-hand IOC table (ransom-note hash, exploit and payload addresses) | Unit 42 | publication |
| 2026-12-13T00:12Z (Figure 2, image-read) | The return of what Unit 42 calls the Sorry operator fails with HTTP 404 because of the lock-out (Unit 42's text: "about 4.5 hours later") | Unit 42 | ✔ observed (honeypot) |
| 2026-12-13T03:29Z (Figure 2, image-read) | After a restore, the honeypot is encrypted again, about 45 minutes after the exploit path reopened (text); "this time the attack came directly from the payload host" 198.211.104[.]54 (text) | Unit 42 | ✔ observed (honeypot, network capture) |
| 2026-12-13T22:20Z | Unit 42 update (2:20 p.m. PT) publishes the second deployment | Unit 42 | publication |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Huntress | Unit 42 |
| --- | --- | --- | --- |
| NemesIIS exploitation of the IIS worker shortly before the ransomware; Unit 42: a short burst of requests using the cookieless `/(X(A))/` segment against WinSxS pages, one exploit request carrying the attack to encryption with no reconnaissance | T1190 Exploit Public-Facing Application | ✔ | ✔ |
| Payload delivery: the injected code reads a payload URL from a custom `X-` request header whose name changes every run, downloads `data.js` (a .NET assembly carrying the encrypted encryptor and the MSBuild project template) from 198.211.104[.]54 and runs the loader `single_any` in memory with `Assembly.Load`. Huntress analysed `payload.dat` from the `DeviceHealth_<10hex>` folder; how it arrived is not reported | T1105 Ingress Tool Transfer; T1620 Reflective Code Loading | | ✔ (network capture) |
| Code in the IIS worker writes a staging record: Huntress `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (work folder, marker, `admin=False`, the `schtasks.exe /Create` command); Unit 42 `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` and files under `C:\Windows\Temp\H_<6hex>\` | | ✔ | ✔ |
| Scheduled task `\Microsoft\Windows\DeviceHealth\D<10hex>` registered from `task.xml` with `schtasks.exe /Create /XML`: author Microsoft, hidden, fires on registration, principal SYSTEM. Unit 42 lists the task (deleted by the encryptor before encryption) but does not say whether it launched MSBuild | T1053.005 Scheduled Task; T1036.004 Masquerade Task or Service | ✔ | ✔ (task listed) |
| `MSBuild.exe` runs `project.xml` as SYSTEM; a `CodeTaskFactory` inline task compiles C# (`csc.exe`, `cvtres.exe`). Huntress: launched by the scheduled task. Unit 42: the loader starts `MSBuild.exe` (text; Figure 1, image-read, shows `w3wp.exe` → `MSBuild.exe`); Exchange application pools run as LocalSystem, so every stage runs as SYSTEM | T1127.001 MSBuild | ✔ | ✔ |
| Loader gate (administrator or `\SYSTEM`), AES-256 decryption, `Assembly.Load` of the encryptor in memory; no ransomware executable on disk | T1140 Deobfuscate/Decode; T1620 Reflective Code Loading | ✔ (sample analysis) | ✔ |
| Marker file `C:\ProgramData\DeviceHealth_marker_<10hex>.txt` records the user and payload status | | ✔ (sample analysis) | |
| Stops SQL Server and MySQL services | T1489 Service Stop | ✔ | ✔ |
| Checks whether the server is joined to a Windows domain | T1082 System Information Discovery | ✔ | |
| Encrypts files via temporary `.tmpab` / `.tmpac` names, renames them to `.sorry` and writes `README.md` notes with a qTox contact. Unit 42: per-run RSA-2048 key pair wrapped with "the operator's public key" and a per-file AES-256 key, no weakness found that allows decryption; encryption reached the Exchange and IIS directories and took Outlook on the web, the Exchange admin center and Exchange Web Services offline | T1486 Data Encrypted for Impact | ✔ | ✔ |
| Beacon to 198.211.104[.]54: Huntress (sample analysis) a raw HTTP `GET /favicon.ico`, spoofed Host `google[.]com`, User-Agent beginning `Chrome-`; Unit 42 (network capture) progress beaconed as `/favicon.ico` requests carrying status, host name and user name in the User-Agent; port 80 (Figure 1, image-read) | T1071.001 Web Protocols | ✔ (sample analysis); that host data or key material rides in the User-Agent is ~ (the Huntress analyst's own inference) | ✔ (network capture: status, host name, user name) |
| Deletes `payload.dat`, `project.xml`, `task.xml`, the task and the staging folder; Unit 42: the staging files are deleted almost immediately and the encryptor deletes the task before encrypting | T1070.004 File Deletion; T1070.009 Clear Persistence | ✔ | ✔ |
| Lateral movement or data exfiltration | | | not observed (Unit 42) |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 198.211.104[.]54 | Huntress: c2 (encryptor beacon target in its analysed sample; port not recovered). Unit 42: payload host and encryptor communication; exploit source on 2026-12-13 | Not stated in either text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13) | 2026-12-12 to 2026-12-13 | Huntress, Unit 42 |
| hxxp://198.211.104[.]54/data.js | download_url (`data.js`, the .NET assembly carrying the encrypted encryptor and MSBuild template) | same host | 2026-12-12 to 2026-12-13 | Unit 42 |
| 168.144.137[.]247 | exploit_source (2026-12-12) | Not stated in the text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13) | 2026-12-12 | Unit 42 |

## Indicators and detections

- [indicators.md](../indicators.md): 40 distinct values carry C-01, graded per row by what a match on that value ties to the cluster. 18 are high: the values that carry the shared contact or server, or come only from the two intrusions they tie (the Huntress sample's hashes, AES key and IV, the qTox ID and 198.211.104[.]54 from both vendors, and Unit 42's exploit source, payload URL, per-run headers and ransom-note hash). The other 22 are medium: kit values (task, folder, staging and marker patterns, module, class and mutex names, `.sorry`), which tie a new activity by capability only, and values from Huntress incidents tied only by the kit (task `D4fa56c1087`; folder `9ed200e6d1`, which Huntress does not tie to an incident or to the sample). Four values are reported by both vendors: 198.211.104[.]54, the qTox ID, `C:\ProgramData\DeviceHealth_<10hex>\project.xml` and `<any>.sorry`. Huntress adds the task and folder patterns, the staging record `C:\Windows\Temp\nemesis_url-main_<PID>.txt`, the hashes of `payload.dat`, `project.xml` and `FileEncryptor20.dll`, the loader AES key and IV and mutex `Global\WinSingle`. Unit 42 adds 168.144.137[.]247, hxxp://198.211.104[.]54/data.js, the per-run headers `X-ATOUXL`, `X-BEEWOS`, `X-XPRKPD` and `X-JBWHIR`, the modules `single_any` and `FileEncryptor20`, the staging paths `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` and `C:\Windows\Temp\H_<6hex>\<any>.txt`, the task pattern spelled `\Microsoft\Windows\DeviceHealth\D<any>` and the ransom note SHA-256 `c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe`. Generic values from this activity are in the indicator set without the C-01 tag, because they occur legitimately on their own: `net stop MSSQLSERVER`, the `wmic.exe` SQL Server stop command, the ransom note name `README.md` (both vendors) and the spoofed Host google[.]com.
- [detections.md](../detections.md): [D-04](../detections.md#d-04-device-health-scheduled-task-runs-msbuild-as-system-then-stops-databases-sorry-loader) (task or IIS worker starting MSBuild as SYSTEM, then service stops), [D-07](../detections.md#d-07-sorry-loader-staging-files-and-encryption-artifacts) (staging files, both staging-record paths, and encryption artifacts), [D-09](../detections.md#d-09-sorry-encryptor-beacon-with-a-spoofed-google-host-header) (beacon, derived and untested), [D-13](../detections.md#d-13-product-and-waf-coverage-named-by-huntress) (Huntress Ransomware Canaries). [D-01](../detections.md#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs) notes the per-run payload-URL header.

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Were the `project.xml` contents recovered? | Huntress | The IOC table says the contents of the on-disk `project.xml` were not recovered; Update #8 analyses a copy unpacked from `payload.dat` and gives its hashes. Both can be true: the loader deletes the on-disk file after use | VARIANT (two copies of one file, not two exclusive claims) |
| Staging record path | Huntress; Unit 42 | Huntress: `C:\Windows\Temp\nemesis_url-main_<PID>.txt` on Windows Server 2012 R2 hosts. Unit 42: `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` on an Exchange server whose OS it does not state. Likely reason: different hosts and Windows versions (newer Windows builds give SYSTEM processes `C:\Windows\SystemTemp` as their temp folder, our reading) or a different loader build; the separator also differs (`-` versus a folder), which the temp folder alone does not explain. Huntress's regex `nemesis_url-main_[0-9]+.txt` does not match Unit 42's path | VARIANT |
| What starts `MSBuild.exe` | Huntress; Unit 42 | Huntress: a scheduled task runs MSBuild as SYSTEM, and the staging record shows `admin=False`. Unit 42: the loader starts `MSBuild.exe` on Exchange (Figure 1, image-read, shows `w3wp.exe` → `MSBuild.exe`), where application pools run as LocalSystem, and Unit 42 calls that pair a high-fidelity sign of compromise; it also lists the Device Health task. Both can be true on different hosts. Our reading, untested: the loader may start MSBuild directly when it already runs as SYSTEM and fall back to the task otherwise | VARIANT |
| How the payload reaches the host | Huntress; Unit 42 | Huntress analysed `payload.dat` in the `DeviceHealth_<10hex>` folder; Unit 42 saw the injected code download `data.js` into memory. Whether `data.js` is what Huntress's hosts stored as `payload.dat` is not reported | VARIANT (complementary views; not exclusive) |
| Task and encryptor spellings | Huntress; Unit 42 | Task `\Microsoft\Windows\DeviceHealth\D<10hex>` (Huntress) and `D<ID>` with no length (Unit 42); encryptor `FileEncryptor20.dll` (Huntress) and `FileEncryptor20` (Unit 42) | VARIANT (one artifact at different precision; noted on the rows of both sources) |

**Same incident?** No. Before counting Unit 42's observations as corroboration we checked for same-incident markers: Huntress's victims are customer Windows Server 2012 R2 hosts that Huntress had isolated and that were returned to service; Unit 42's victim is an Exchange server, its unpatched honeypot per the 2026-12-13 update (that the 2026-12-12 victim is the same server is our reading). The staging-record path and the parent of `MSBuild.exe` differ. Only the date (2026-12-12) and the attacker's own artifacts (server, contact, kit) match, which is what the cluster is defined by, not a victim marker. We therefore treat them as different intrusions and add no `SAME-EVENT?` note. The r3nzsec Exchange case relayed by Lupovis, which AGENTS.md names as a possible same event with Unit 42's Sorry case, is not yet processed; that check belongs to its ingest.

## Possibly related

_Low-confidence links that do not make the activity a member._

None yet.

## Open questions and intelligence gaps

- **Do the contact and server recur across Huntress's other incidents?** Unit 42 shows that the qTox ID and 198.211.104[.]54 recur across vendors. Whether the samples of Huntress's other Update #8 incidents (for example task `D4fa56c1087`) carry the same qTox ID, AES key and beacon address is not reported; if they do, those incidents move from medium to high. Resolved by other incidents' samples or another source's reporting.
- **One operator or a brand?** The shared contact and server show one operation or brand. Whether Sorry is run by one group or with affiliates, and whether Sorry activity before NemesIIS (Unit 42: the family "emerged in 2026") uses this contact and server, is not reported. Hands-on tradecraft beyond the kit, or infrastructure shown exclusive to these intrusions, would be needed for `same operator`. Unit 42 links WatchGuard's ransomware tracker entry for the family ([Sorry](https://www.watchguard.com/wgrd-security-hub/ransomware-tracker/sorry-worm)), which we have not processed.
- **How was SYSTEM obtained on Huntress's hosts?** On Exchange the application pools run as LocalSystem (Unit 42). On Huntress's Windows Server 2012 R2 hosts the staging record shows `admin=False`, yet creating the SYSTEM task needs administrative rights; the privilege path there is not reported.
- **Delivery on Huntress's hosts:** whether `payload.dat` arrived through the same header-carried URL and `data.js` download that Unit 42 captured is not reported.
- **Scale:** Huntress's incident and organisation counts are not stated; Unit 42 reports one Exchange server. Other victims of the payload server are not reported.
- **Beacon content:** Unit 42 saw status, host name and user name in the User-Agent; whether the wrapped per-run RSA key is ever sent is not reported. The port (80) is legible only in Unit 42's Figure 1 (image-read).
- **Exploit sources:** only 168.144.137[.]247 and 198.211.104[.]54 are published in text; Huntress publishes none for this activity.
- **Windows version and staging path:** whether the `SystemTemp` versus `Temp` difference follows the OS version is our reading, not reported by either vendor.

## Sources

- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #8 (2026-12-12) and IOC table
- [Unit 42: NemesIIS: Critical Unauthenticated Vulnerabilities in Microsoft IIS, ASP.NET Actively Exploited](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/), updates of 2026-12-12 (Sorry ransomware delivered through NemesIIS, Figure 1 (image-read), IOC table) and 2026-12-13 (Cluster 2: Sorry Ransomware Returns, Figure 2 (image-read))
