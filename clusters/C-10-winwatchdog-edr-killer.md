# C-10: WinWatchdog EDR killer (179.43.175[.]22)

**Cluster confidence:** high · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the WinWatchdog deployments Acronis saw on many servers and the Variant E server Field Effect describes are one operation run from one download and C2 server, 179.43.175[.]22. A PowerShell installer, delivered through the exploit, fetches a side-load package (`avkiller_2d.zip`: a genuine Zoom-signed `zoom.exe`, a malicious `WINMM.dll` and an encrypted payload) and an implant (`v8agent.exe`, saved as `C:\ProgramData\winsvc.exe`) from 179.43.175[.]22[.]nip[.]io, layers persistence (`WinComponent`, `WinUpdate`, `WinWatchdog`) and prints `ARTEX-P5-` status lines. Where the app pool ran as a local administrator, the second stage unloaded and deleted Microsoft Defender and another vendor's endpoint protection within 26 seconds and read LSASS memory (Acronis); under the default ApplicationPoolIdentity it was written to disk and never ran.

The high grade covers Acronis's WinWatchdog deployments (mostly against servers in Europe and Asia-Pacific between 2026-12-09 and 2026-12-10) and Field Effect's Variant E server (2026-12-10), tied by two kinds of overlap: the same download server and URLs in the same days (infrastructure) and the same installer, persistence names and package files with identical hashes (`WINMM.dll` `64e12790…`, `config_oegzvp.tmp` `a976f0d5…`) (capability). Acronis itself says it groups the activity "with high confidence by its installer, infrastructure and payloads". One operator is not shown: the server and kit tie the deployments, and nothing published shows who runs them.

- **Evidence base:** at least 2 independent observations: Acronis's endpoint telemetry and partners' IIS logs (many servers; "the largest overnight wave in our telemetry"; count not given) with its sandbox detonation of the package, and Field Effect's victim telemetry and payload retrieval (one server). The victims cannot be compared, so some overlap is possible. Sophos's IOC CSV lists the same host and URLs with SHA-1 hashes of `v8agent.exe`, `avkiller_2d.zip`, its `winmm.dll` and an EDR-killer file ("Seen in telemetry"; no date, victim or activity), a further vantage point that may describe the same deployments, so it is not counted.
- **Defined by:** shared infrastructure
- **Main alternative:** the installer and package are a crypting-service product or shared kit that several operators use. Acronis notes that the same Zoom binary is FudCrypt's Zoom template and that FudCrypt's top tier adds the same UAC bypass, which "suggests possible reuse" of the template, but the payload packaging, persistence and other hashes do not match FudCrypt's published builds, and it has not established a link. A shared kit would still leave the one download and C2 server tying these deployments together.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Acronis | WinWatchdog ("which we track as WinWatchdog after the scheduled task it uses to reinstall its implant"); an EDR-killer operation | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Field Effect | Variant E: security-tool disabling and persistence | [Field Effect, Update 5](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Blackpoint Cyber (relayed by Field Effect; not processed) | FleetAgent V8, for the implant `v8agent.exe` | [Field Effect, Update 10](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), relaying [Blackpoint Cyber](https://blackpointcyber.com/blog/nemesiis-exploitation-attempts-and-asp-net-machine-key-target/) |
| Sophos | No name: the host, URLs and hashes in its IOC CSV ("From attack chain originating with avkiller_2d.zip; related to EDR killer"); payload detections `ATK/KillAV-PO` and `CXmal/KillAV-HU` | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-09T14:39:58Z | Compile timestamp of the EDR killer embedded in the second stage; the package's zip entries are dated December 9, 2:40 PM (no time zone recorded). Acronis: if the packing machine's clock was UTC, the payload was compiled a minute before it was packed, less than a day after the patch | Acronis | ✔ observed (sample analysis) |
| 2026-12-09 to 2026-12-10 | WinWatchdog's overnight wave, mostly against servers in Europe and Asia-Pacific | Acronis | ✔ observed (endpoint telemetry) |
| by 2026-12-10 | Field Effect reports Variant E on one server (Update 5) and analyses the package (Update 6) | Field Effect | ✔ observed (victim telemetry, payload retrieval) |
| 2026-12-10T03:13Z | On one domain controller, the operator exploits the server from 179.43.140[.]215 (same /16 as the download server), runs `hostname & whoami`, then the installer; its output returns in one 325 KB response | Acronis | ✔ observed (IIS logs and endpoint telemetry) |
| 2026-12-10T03:46:23Z | The loader decrypts its second stage to `C:\Windows\Temp\tmpD353.tmp` on that server; the site runs under DefaultAppPool, so the UAC bypass has nothing to elevate and the second stage never runs | Acronis | ✔ observed |
| 2026-12-10T05:35Z | The installer runs again on that server; Acronis has added the implant hashes to its blocklist, and the operator's sixteen follow-up requests return errors | Acronis | ✔ observed |
| 2026-12-10 | Sophos's IOC CSV lists the host, URLs and SHA-1 hashes (with 2026-12-10 additions) | Sophos | publication ("From Sophos telemetry") |
| 2026-12-10T22:10Z | Acronis publishes its analysis | Acronis | publication |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Acronis | Field Effect |
| --- | --- | --- | --- |
| NemesIIS exploitation, `hostname & whoami` | T1190 Exploit Public-Facing Application; T1033 System Owner/User Discovery | ✔ (from 179.43.140[.]215 on one server) | ~ (Field Effect's assessment of the vector) |
| PowerShell installer downloads `avkiller_2d.zip` into `%TEMP%\W<digits>\` and runs its `zoom.exe` hidden | T1059.001 PowerShell; T1105 Ingress Tool Transfer | ✔ | ✔ |
| Installer fetches `v8agent.exe` as `C:\ProgramData\winsvc.exe`, which beacons to 179.43.175[.]22:443 (port given separately), and tries to fetch `credscan6.ps1` | T1105; T1071.001 Web Protocols | ✔ | ✔ (the `v8agent.exe` download only) |
| Persistence: `WinComponent` Run value (HKCU and HKLM), `WinComponent.lnk` in the common Startup folder, tasks `WinComponent`, `WinUpdate` (startup, SYSTEM) and `WinWatchdog` (every five minutes, re-downloads the implant) | T1547.001 Registry Run Keys / Startup Folder; T1053.005 Scheduled Task | ✔ ("five layers of persistence") | ✔ (six methods) |
| Machine-readable status lines `ARTEX-P5-RUN\|…`, `-LNK\|OK`, `-FILE\|True`, `-SIZE\|…`, `-PROC\|…`, `ARTEX-P5-DONE` | T1059.001 | ✔ | ✔ (`ARTEX-P5-` lines) |
| Signed `zoom.exe` (`ZoomOutlookMAPI64.exe` 6.2.10) side-loads `WINMM.dll` | T1574.002 DLL Side-Loading | ✔ | ✔ |
| Loader copies the three files to `%APPDATA%`, registers tasks `ZV7HqjIjz5` (logon, highest privileges) and `ZV7HqjIjz5Svc` (startup, SYSTEM), decrypts `config_oegzvp.tmp` to `tmp<hex>.tmp`; XOR-hidden strings name AVG, ESET, Bitdefender and probably Defender processes | T1053.005; T1140 Deobfuscate/Decode; T1518.001 Security Software Discovery | ✔ (sample analysis) | ~ ("appears to be" an encrypted payload) |
| UAC bypass through the CMSTPLUA COM object (UACMe method 41), masquerading as `explorer.exe`; `DllHost.exe` starts `cmd /c rundll32 "<temp>\tmp<hex>.tmp",DWriteCreateFactory`. Works only where the app pool account is a local administrator | T1548.002 Bypass UAC; T1036 Masquerading; T1218.011 Rundll32 | ✔ | |
| Second stage (`memory_loader.dll`) maps an embedded PE in memory, which Acronis says "appears to be" the EDR killer | T1620 Reflective Code Loading | ✔ (sample analysis) | |
| EDR killer: `Set-MpPreference` disables Defender scanning; `fltmc` unloads `WdFilter` and `WdNisDrv`; registry subkeys of `WdFilter`, `WdNisDrv`, `WdBoot` and `MpKsl` deleted; Defender tasks disabled; Defender, Defender for Endpoint and Security Health files deleted; another vendor's filter drivers unloaded and its folder deleted; three vulnerable drivers dropped (including Paragon `biontdrv.sys` and Lenovo `BootRepair.sys`); status logs `biont_status.log` and `hwa_status.log`; 26 seconds, no network connections in the sandbox | T1562.001 Disable or Modify Tools; T1068 Exploitation for Privilege Escalation; T1543.003 Windows Service | ✔ (sandbox and victim telemetry) | |
| LSASS memory read by the second stage | T1003.001 LSASS Memory | ✔ (victim telemetry) | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| 179.43.175[.]22 | payload_host; c2 (port 443) | not stated; Acronis notes the same /16 holds a ScreenConnect server in Ctrl-Alt-Intel's FudCrypt operator indicators, "a weak signal" it does not treat as a link | 2026-12-09 to 2026-12-10 (Acronis's wave) | Acronis, Field Effect, Sophos |
| 179.43.175[.]22[.]nip[.]io and hxxps://179.43.175[.]22[.]nip[.]io/dl/avkiller_2d.zip, `/dl/v8agent.exe` | payload_host, download_url; c2 (WebSocket, `wss://179.43.175[.]22[.]nip[.]io/agent`, Blackpoint via Field Effect) | nip[.]io wildcard DNS for the address above | 2026-12-09 to 2026-12-10 | Acronis, Field Effect, Sophos; Field Effect (via Blackpoint Cyber) for the WebSocket C2 |
| hxxps://179.43.175[.]22/dl/credscan6.ps1 | download_url | same address | 2026-12-10 (one server) | Acronis |
| 179.43.140[.]215 | exploit_source | not stated (same /16) | 2026-12-10T03:13Z | Acronis; Field Effect (via researchers), very likely Acronis's |

## Indicators and detections

- [indicators.md](../indicators.md): C-10 high: the two addresses, the nip[.]io host, the three URLs, `avkiller_2d.zip`, `v8agent.exe`, `C:\ProgramData\winsvc.exe`, the `WinComponent` Run values, shortcut and task, the `WinWatchdog`, `ZV7HqjIjz5` and `ZV7HqjIjz5Svc` tasks, `config_oegzvp.tmp`, the status logs, `ARTEX-P5-DONE`, the hashes of the package, `WINMM.dll`, the encrypted and decrypted second stage and the implant (Acronis, Field Effect), and Sophos's SHA-1 hashes of `v8agent.exe`, `avkiller_2d.zip`, its `winmm.dll` and the EDR-killer file (Sophos also has name rows for `avkiller_2d.zip` and `config_oegzvp.tmp`, from those hashes' labels). C-10 medium: `%TEMP%\W<digits>\`, `%TEMP%\W<digits>\zoom.exe`, `%APPDATA%\zoom.exe`, and Sophos's three hashes "Related to v8agent.exe" (relation not explained). Generic and untagged: `zoom.exe` and its signed hash, `WINMM.dll`, the `WinUpdate` task and the three vulnerable-driver hashes.
- Field Effect's relayed rows (Updates 10 to 12 and its IOC table, via Blackpoint Cyber and unnamed researchers) carry C-10 high: the FleetAgent V8 and package hashes, `v8agent.exe` (Blackpoint's identification of it as FleetAgent V8), the nip[.]io host, mutex `Global\pdbehhhxzp`, the random-suffix examples `WinUpdateE7RH`, `WinUpdateZUJS3` and `WinComponentJVHZF`, the `ZV7HqjIjz5` tasks, the status logs and 179.43.140[.]215. The `ARTEX-AVK-` status prefix is C-10 medium. Relays add no observation to the evidence base.
- [detections.md](../detections.md): [D-19](../detections.md#d-19-security-tool-disabling-and-persistence-from-the-iis-worker) (installer persistence, side-load, UAC bypass, EDR killer and status lines); [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (the compiler-then-shell sequence); [D-24](../detections.md#d-24-sophos-product-coverage-named-by-sophos) and [D-25](../detections.md#d-25-acronis-product-coverage-named-by-acronis) (vendor coverage).

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Number of persistence methods | Field Effect / Acronis | Field Effect counts six methods; Acronis describes five layers (the `WinComponent` Run value in HKCU and HKLM, the shortcut and three tasks) plus the loader's own two tasks | Neither: the same mechanisms, with the Run value counted once or twice (our reading) |
| Hash types | Acronis / Sophos | Acronis gives SHA-256 values for the package and implant, Sophos SHA-1 values for the same files; the types differ, so the files cannot be compared | Neither (not comparable) |
| Persistence names | Acronis / Field Effect (via researchers and Blackpoint Cyber) | Acronis names the Run value and tasks `WinComponent` and `WinUpdate`; Field Effect relays installations whose names carry a random suffix (`WinUpdateZUJS3`, `WinComponentJVHZF`, `WinUpdateE7RH`) and status lines beginning `ARTEX-AVK-` rather than `ARTEX-P5-` | VARIANT (match the prefixes) |
| The name AVKiller | Acronis / Sophos | The archive name matches Sophos's EDR-killer family name "AVKiller"; Acronis says neither the techniques nor the indicators match Sophos's published reporting on that family | Neither: a shared label (Acronis) |

## Possibly related

_Low-confidence links that do not make the activity a member._

None. Acronis's reading that the Zoom loader template may come from the FudCrypt crypting service concerns a commercial product outside NemesIIS activity in this repository; the shared /16 with a FudCrypt operator's ScreenConnect server is, in Acronis's words, a weak signal, and neighbouring addresses are not an overlap under our rules. Microsoft's ARTEX command marker (one example, `artex-7421`; the `artex-<number>` format is our reading) (Unclustered, [README](README.md)) shares only the framework name with the `ARTEX-P5-` lines. Microsoft says threat actors (plural) use ARTEX and tracked it before NemesIIS was disclosed, so a shared framework name is a capability that predates this activity, not an overlap with one operation.

## Open questions and intelligence gaps

- **Who reads the status lines:** Acronis says the machine-readable output "suggests" an automated operator; neither Acronis nor Field Effect ties the `ARTEX-P5-` prefix to the ARTEX platform or to Sophos's and Microsoft's ARTEX reporting (Acronis found no link beyond the name). [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) says ARTEX "frequently writes its framework name and an intent number into the commands it runs" (its example `cmd /c echo artex-7421`); whether `P5` is such a number is not reported, and Field Effect notes that the formats differ.
- **Scale:** Acronis gives no server count for the wave; how many servers ran the EDR killer (app pool as local administrator) is not reported.
- **Follow-on:** Acronis has seen no encryption or lateral movement from WinWatchdog so far, but calls removing endpoint protection typical of access brokers and ransomware affiliates; who uses the prepared servers is unknown.
- **The implant:** Blackpoint Cyber, relayed by Field Effect, identifies `v8agent.exe` as FleetAgent V8, a Go remote access trojan whose C2 is a WebSocket at `wss://179.43.175[.]22[.]nip[.]io/agent`, with mutex `Global\pdbehhhxzp`. Its commands are not described in any report processed here; Blackpoint's report is not processed.
- **FudCrypt:** whether the operator is a FudCrypt customer is not established.

## Sources

- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): One server, nine visitors; WinWatchdog; Hunting; Indicators of compromise
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 5 (Variant E), Update 6 (payload analysis), Update 10 (2026-12-14, relaying [Blackpoint Cyber](https://blackpointcyber.com/blog/nemesiis-exploitation-attempts-and-asp-net-machine-key-target/), not processed) and the IOC table as of 2026-12-16
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (2026-12-10 and 2026-12-11)
- [Microsoft: Critical ASP.NET and IIS vulnerabilities: Exploitation, mitigation, and Microsoft guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) (2026-12-11, updated 2026-12-12): ARTEX post-breach activity (the `artex-7421` command marker), compared under Open questions and Possibly related; not a source of C-10 activity
