# C-08: ENDNMSS web shell deployment toolset

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-14

## Bottom line

We assess that the web shell deployment attempts Field Effect saw on several servers are probably (likely, 55–80%) one toolset, tied by a shared output format: each step runs through `w3wp.exe`, clears `%TEMP%\o` and `%TEMP%\e`, writes its output to `%TEMP%\o` and ends with `echo ENDNMSS`. The same format opens with a `whoami` check that Field Effect lists among the exploit checks (Variant F). The three steps test execution, read the web root's location from `applicationHost.config`, and decode a Base64 C# web shell with `certutil -decode` into `C:\inetpub\wwwroot\w<8hex>.aspx`; an endpoint policy blocked the decode on the servers Field Effect monitors, and no web shell was written there. One operator is not shown.

The medium grade covers the `ENDNMSS` check and the three-step deployment attempts, tied by one capability overlap: the `ENDNMSS` marker and output convention, which Field Effect says "ties these deployment attempts to that exploit check format" and which no other source reports.

- **Evidence base:** at least 2 independent observations, Field Effect's victim telemetry only ("the servers"; the count is not given). Acronis lists `ENDNMSS` among the markers of its nms collector without saying where it appeared, and saw `w<hex>.aspx` web shells decoded with `certutil`; neither is tied to these attempts, so neither is counted (Possibly related).
- **Defined by:** same kit
- **Main alternative:** the marker belongs to a framework or script shared by several operators, so the attempts are one tool used by unrelated actors. Field Effect does not attribute them and notes that AI agent frameworks may make different operators' steps look alike.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Field Effect | "Web shell deployment attempts"; the check is one of the Variant F formats, "ending with the string ENDNMSS" | [Field Effect, Update 6](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| by 2026-12-10T06:00Z | Field Effect reports blocked `certutil` web shell writes (Update 6); the archived copy of 2026-12-10T15:07Z shows the three steps and the `ENDNMSS` check | Field Effect | ✔ observed (victim telemetry) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Field Effect |
| --- | --- | --- |
| NemesIIS exploitation of the IIS worker | T1190 Exploit Public-Facing Application | ~ (Field Effect's assessment of the vector) |
| `whoami` into `%TEMP%\o`, ending `ENDNMSS` | T1033 System Owner/User Discovery | ✔ |
| `findstr /i "physicalPath"` in `applicationHost.config` to find the web root | T1083 File and Directory Discovery | ✔ |
| `certutil -decode %TEMP%\s.b64` into `C:\inetpub\wwwroot\w<8hex>.aspx`, then delete `s.b64` | T1140 Deobfuscate/Decode Files or Information; T1505.003 Web Shell | ✔ (attempted, blocked) |
| Web shell runs the Base64 command in parameter `p` with `cmd.exe /c`, the name split into three fragments | T1505.003 Web Shell; T1027 Obfuscated Files or Information | ✔ (code of the attempted file; never written on monitored servers) |

## Infrastructure

_Defanged indicators only._

None reported: the steps arrive through the exploit itself and Field Effect publishes no source address for them.

## Indicators and detections

- [indicators.md](../indicators.md): the `ENDNMSS` `whoami` command, the `physicalPath` command, `%TEMP%\s.b64` and `C:\inetpub\wwwroot\w<8hex>.aspx` are C-08 medium, as is Acronis's bare `ENDNMSS` row (with `ALSO-LINKED: C-11 medium`). Acronis's `w<any>.aspx` is generic and untagged. The `certutil -decode` command is not a row, because its file name has a random part; it is in detections.
- [detections.md](../detections.md): [D-18](../detections.md#d-18-web-shell-written-into-the-web-root-by-the-iis-worker) (web shell writes) and [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (the `ENDNMSS` marker).

## Discrepancies and variants

_Where sources disagree or differ._

None yet.

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| The nms cloud-credential collector ([C-11](C-11-nms-cloud-credential-collector.md)) | Acronis lists `ENDNMSS` among the nms "tool markers" without saying where it appeared; the nms recon Acronis describes writes its output to `C:\Windows\Temp\nms<digits>.txt`, a different convention. One shared marker with no context | low | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Acronis's long-tail web shells `w<hex>.aspx`, decoded with `certutil` and written to web roots | Same naming (`w` plus hex) and decode method as the attempts here; Acronis gives no length, marker, date or tie to `ENDNMSS`, and a `w` prefix is generic | low | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |

The `%TEMP%\o` / `%TEMP%\e` output files shared with commands in the `NEMESIIS-END` wrapper (retired [C-07](C-07-nemesiis-end-toolset.md); now C-14, C-15 and C-16 downloads) are not recorded as a link: one-letter output files are generic, and Acronis calls `NEMESIIS-END` a public exploit marker shared by every user of the exploit.

## Open questions and intelligence gaps

- **Scale and dates:** the number of servers and the times of the attempts are not given.
- **Success elsewhere:** the decode was blocked where Field Effect has an endpoint policy; whether the same attempts wrote web shells on unprotected servers is not reported. Acronis's `w<hex>.aspx` shells, decoded with `certutil` and written, may be such cases; Acronis gives no detail that would tie them.
- **`ENDNMSS` under nms:** where Acronis saw the marker, and whether its nms operator also ran these steps, is not reported.
- **Follow-on:** what the operator did after a failed write, and whether the `.ashx` handler written with `[IO.File]::WriteAllBytes` (unclustered) is the same operator's workaround, is not reported.

## Sources

- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 6 (2026-12-10), Variant F and Web shell deployment attempts
- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): The long tail; Indicators of compromise (`ENDNMSS` under nms)
