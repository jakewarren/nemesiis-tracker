# C-17: NMS-marker operator sweeping Japan (91.213.189[.]7)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the NemesIIS campaign against IIS servers in Japan and Indonesia that Lupovis reconstructs from one operator's working directory was probably (likely, 55–80%) run by one operator from one rented server, 91.213.189[.]7, from 2026-12-10 to 2026-12-15. The operator's 164 Python scripts, which Lupovis reads as written by an AI coding agent taking orders from a person ("the user's hard gate"), confirmed 3 of 934 listed servers on 2026-12-14, ran commands on them and read their web-configuration connection strings, recorded SYSTEM on one of five servers in Indonesia and Singapore, and failed to install a C# reverse beacon and an `AppInit_DLLs` DLL beacon. Its request markers and beacon carry an `NMS` prefix: `NMS-<8hex>` returned in `X-Marker`, `X-Nms-O<digits>` response headers, `NMSPLANT<any>.txt` write tests and the beacon line `NMSRV12|`.

The medium grade covers the activity in Lupovis's data set only. The server, the scripts, their logs and the SSH keys tie it together (infrastructure, and an operator's hands-on sequence), but all of it is one data set seen by one source, so it counts as one independent observation, not two kinds of overlap from separate evidence. We grade it medium until a second vantage point, such as victim telemetry or sensor traffic from 91.213.189[.]7, shows the same server or markers. The verdicts in the data (`VULN-CONFIRMED`, `TRUE-EXEC-VERIFIED`, `DB-CRED-READ`) are the operator tools' own records; Lupovis tested no target and did not open the files that hold victim data.

- **Evidence base:** 1 independent observation: Lupovis's copy of the operator's server data (40,833 files, 1.22 GB; tool logs, 14,507 saved requests and 10,803 responses). How Lupovis obtained it is not stated.
- **Defined by:** same operator (one working directory, one rule book repeated across the scripts, one server for scanning, callbacks, staging and storage)
- **Main alternative:** the server or the directory is shared by more than one person or project: about 370 files on the same machine belong to other projects (a Telegram poster, WordPress and TeamCity exploit tools, a ColdFusion callback listener, a hosting-panel backdoor), which Lupovis reads as the same operator's other jobs. A second alternative is that the data set Lupovis holds is incomplete, so the funnel counts are lower bounds.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Lupovis | "one operator", "this operator"; the tools call the server "vps4" | [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed) |

## Timeline (UTC)

_Dated events in time order. All from the operator's own timestamps as Lupovis reports them._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-05 | Date in the comment of an SSH deployment key on the server (`pen-deploy-2026-12-05`) | Lupovis | ✔ operator data |
| 2026-12-08T01:14Z, 04:36Z | First target pool files for Indonesia and Japan, built from a public internet search engine by hostname endings (`.go.jp`, `.lg.jp`, `.ac.jp`, `.ed.jp`, `.or.jp` and Indonesian equivalents) | Lupovis | ✔ operator data |
| 2026-12-10T15:42Z to 17:28Z | First Japan round: 103 endpoints, up to 30 requests each, marker hit on 6 | Lupovis | ✔ operator data |
| 2026-12-10T18:37Z to 19:03Z | Indonesia round: 65 endpoints, marker hit on 6 | Lupovis | ✔ operator data |
| 2026-12-11T10:33Z to 17:03Z | Follow-ups and a re-fire find every Japanese hit dead (88 endpoints, alive 0); Indonesia re-fire finds 1 alive | Lupovis | ✔ operator data |
| 2026-12-11T20:46Z | Retest marks 5 servers alive for commands (4 Indonesia, 1 Singapore) | Lupovis | ✔ operator data |
| 2026-12-11T21:33Z to 22:19Z | Privilege escalation with GodPotato and PrintSpoofer from port 8899: SYSTEM on 1 server | Lupovis | ✔ operator data |
| 2026-12-12T00:12Z to 04:28Z | Two C# beacon attempts on Indonesian servers fail; no check-in on port 9443 | Lupovis | ✔ operator data |
| 2026-12-12T00:22Z to 16:14Z | `SvcTelemetry.dll` delivery attempts against one server | Lupovis | ✔ operator data |
| 2026-12-13T16:36Z to 20:11Z | Three-method sweeps of 94 Japanese targets and the 934 list: marker 0 hits, callbacks sent to 72 and 513 targets with none recorded; five other product families tried on 24 hosts | Lupovis | ✔ operator data |
| 2026-12-14T08:24Z to 08:41Z | Stage 0 on the 934 list: 412 pass (IIS with `X-AspNet-Version`) | Lupovis | ✔ operator data |
| 2026-12-14, before 09:14Z | Stage 1 marker test on 413 servers: 3 confirmed | Lupovis | ✔ operator data |
| 2026-12-14T09:14Z onward | Commands (`TRUE-EXEC-VERIFIED` on all 3) and web-configuration reads (`DB-CRED-READ`: connection strings using Windows integrated security, no password) | Lupovis | ✔ operator data |
| 2026-12-14T16:11Z to 17:16Z | 131-server Tokyo and Osaka list fired without a check: 0 hits | Lupovis | ✔ operator data |
| 2026-12-14 to 2026-12-15T18:32Z | 49 harvest scripts against the 3 servers (stated goals: names, phones, addresses, row counts; a 250 GB folder); watchdogs wait for targets to return | Lupovis | ✔ operator data (goals; what was taken is not shown) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Lupovis |
| --- | --- | --- |
| One rented server for scanning, staging and callbacks | T1583.003 Virtual Private Server | ✔ |
| Target pools from a public internet search engine, by hostname ending, prefecture and page title | T1596.005 Scan Databases | ✔ |
| Stage 0: one harmless `GET /` per server, keeping IIS with `X-AspNet-Version`; then `GET /?nms<4 digits>` | T1595.002 Vulnerability Scanning | ✔ |
| Exploit requests from public templates kept unchanged (`TEMPLATE INTEGRITY FAIL` guard): `GET /(X(A))/:…?x`, no User-Agent, `NMS-<8hex>` marker returned in `X-Marker` | T1588.005 Exploits; T1190 | ✔ |
| Commands in an `X-C` (later `X-Cmd`) request header, output in a response header; callbacks to port 4445; `NMSPLANT<any>.txt` write test | T1059.003 Windows Command Shell | ✔ |
| Discovery: identity, machine name, domain membership, internal addresses, hardware | T1033; T1082 | ✔ |
| Connection strings and application settings read from the web configuration | T1552.001 Credentials In Files | ✔ |
| Harvest scripts: drive walks, table lists, row counts, member tables | T1005 Data from Local System | ✔ (attempts and goals; results not shown) |
| `certutil` downloads from port 8899 | T1105 Ingress Tool Transfer | ✔ |
| GodPotato and PrintSpoofer | T1134.001 Token Impersonation/Theft | ✔ (SYSTEM on 1 server) |
| C# reverse beacon sent as source and compiled on the victim | T1027.004 Compile After Delivery | ✔ (failed) |
| DLL beacon registered under `AppInit_DLLs`, signed-DLL requirement off | T1546.010 AppInit DLLs | ✔ (delivery attempted; not shown loading) |
| Raw TCP beacons on ports 9443 and 9001 | T1095; T1571 | ✔ (configured; no check-in) |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 91.213.189[.]7 ("vps4") | exploit_source, payload_host, c2 | AS967 VMISS Inc., Hong Kong (Lupovis); our lookup (RDAP, 2026-12-19): 91.213.189[.]0/24 `US-HXKVM-20191108`, registrant Hostker LLC, HK | 2026-12-10T15:42Z to 2026-12-15T18:32Z | Lupovis |
| 91.213.189[.]7:4445 | c2 (callback listener, path `/nms<random>`) | same | 2026-12-13 | Lupovis |
| 91.213.189[.]7:8899 and hxxp://91.213.189[.]7:8899/ `GodPotato-NET4.exe`, `PrintSpoofer64.exe`, `SvcTelemetry.dll`, `egress_test.txt`, `stats.aspx` | payload_host, download_url | same | 2026-12-11T21:33Z to 2026-12-12T16:14Z | Lupovis |
| 91.213.189[.]7:9443 | c2 (C# reverse beacon) | same | 2026-12-12T00:12Z to 04:28Z | Lupovis |
| 91.213.189[.]7:9001 | c2 (DLL beacon) | same | not seen in use | Lupovis |

## Indicators and detections

- [indicators.md](../indicators.md): C-17 medium: 91.213.189[.]7, its four ports and five staging URLs; the hashes of `SvcTelemetry.exe`, `SvcTelemetry.dll`, `bd.bat` and both versions of `beacon_src.cs`; `C:\Windows\Temp\SvcTelemetry.dll` and `SvcTelemetry.exe`; `NMSPLANT<any>.txt`; `X-Marker: NMS-<8hex>`, `X-Nms-O<digits>`, `X-Nms-F1`, `NMS-<8hex>`, `NMS<8hex>`, `NMSRV12|<any>|<any>|<PID>`; four SSH key fingerprints. Untagged: the public tools GodPotato and PrintSpoofer (names and hashes, medium), the header names `X-C`, `X-Cmd` and `X-Marker` (used by other tools), and the generic `X-Nonce`, `egress_test.txt` and `bd.bat` (low, not to block).
- [detections.md](../detections.md): [D-01](../detections.md#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs) (this operator's request shape, stage-0 probe, `/?nms<4 digits>`, `NMSPLANT` requests and response headers); [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (`w3wp.exe` starting `cmd.exe`, `whoami.exe`, `certutil.exe`, `reg.exe` or `csc.exe`); [D-30](../detections.md#d-30-dll-registered-under-appinit_dlls-with-signing-switched-off) (`AppInit_DLLs`); [D-31](../detections.md#d-31-raw-tcp-beacon-announcing-nmsrv12-c-17) (the beacon).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| `DB-CRED-READ` | Lupovis | The operator's verdict on all three confirmed servers; Lupovis says what was read is the list of connection strings (the default local database entry, one more on one server) using Windows integrated security, with no user name or password | Neither: the operator's label overstates what the log shows (Lupovis) |
| The operator's rules | Lupovis | The corrected Japan round promises "no persistence, no webshell"; within hours the same operator tried two implants on Indonesian servers | Neither: the operator broke its own rule (Lupovis) |
| `beacon_src.cs` | Lupovis | Two hashes for two versions of the beacon source | VARIANT |

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| A tool on Field Effect's honeypot sensors that sent `X-Cmd` with a command echoing `NMS-` plus twelve hex characters and the computer name, user name and processor architecture (Unclustered, exploit checks row) | An `NMS-` marker in an `X-Cmd` payload, both used by this operator; but this operator's marker is `NMS-` plus eight hex characters and its proof is the machine name and .NET version, `X-Cmd` is used by other exploitation too (SANS ISC, relayed by Huntress on 2026-12-11), and Field Effect publishes no source address to compare with 91.213.189[.]7. Capability only | low | [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed) |

Links through the `nms` abbreviation alone are not recorded: it is the vulnerability's name, and unrelated toolsets use it ([C-08](C-08-endnmss-webshell-toolset.md)'s `ENDNMSS`, [C-11](C-11-nms-cloud-credential-collector.md)'s `nms-6f2a91c4`, Unit 42's `nmsadm`). Field Effect's `X-C` header commands on two servers share only the header name, which Lupovis says comes with public request templates. The GodPotato and PrintSpoofer hashes are public tools, so the match with Huntress's GodPotato hash is not an overlap.

## Open questions and intelligence gaps

- **The data set:** how Lupovis obtained it, whether it is complete, and whether the server is still in use are not stated. Sensor or victim traffic from 91.213.189[.]7, or a second report on the `NMS` markers, would raise the grade.
- **What was taken:** a folder of database pull archives (nine archives and three text files, 547 MB) and table files named for member records were not opened, so the victims, their countries and the data are unknown. The harvest notes are goals, not proof of theft.
- **The six lost Japanese hits:** whether the 2026-12-10 emergency IIS updates or filters in front of the servers ("the 400 wall") ended them; Lupovis cannot tell from the operator's side.
- **The implants:** `SvcTelemetry.exe` is listed but not described, and the DLL beacon was not analysed; nothing shows either running.
- **The operator:** comments are in Chinese, folder dates run eight hours ahead of UTC, and two unrelated scripts set the Asia/Kuala_Lumpur time zone; Lupovis makes no attribution and cannot name the agent or model. We make none either.

## Sources

- [Lupovis: NemesIIS in Japan: one operator swept 934 IIS servers and confirmed three](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed) (2026-12-17)
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 10 and IOC table, for the Possibly related honeypot tool
