# Detections

Each entry has an Origin: `vendor-published rule` (rule text from a vendor), `vendor-described logic` (a vendor describes the behavior but publishes no rule) or `derived by bot (untested)` (written by an agent from reported behavior, never run against real data).

Fidelity is `high`, `medium` or `low` as vendor-validated, `untested (vendor says)` when the vendor says it is not yet validated, `not stated` when the vendor gives no validation, or `untested` for derived logic.

Vendor rule text is copied only when its license clearly allows it. Otherwise it is linked and summarized.

## IIS / web logs

### D-01: NemesIIS exploit request in IIS or proxy logs

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (original publication, Request-layer detection, IOC table; relays SANS ISC on the `X-Cmd` variant in Update #7)
- **Rule text:** none published; Huntress gives regexes in its IOC table, summarized here.
- **Log source, fields and prerequisites:** IIS W3C logs (or reverse proxy / WAF logs) with `cs-uri-stem`, `cs-uri-query`, `cs(User-Agent)`, `sc-status` and `time-taken`. Logging a custom request header such as `X-Cmd` needs an IIS custom logging field. Decode the URL repeatedly (percent and Unicode encoding) before matching.
- **Logic:** Huntress describes the published exploit as a set of pieces to match together, not alone:
  - the logged path starts with `/:`, a right double quotation mark (U+201D) and `,1)` in every exploit request Huntress analyzed; Huntress also lists an ASP.NET cookieless-path token such as `/(X(A))/`;
  - Unicode quotation marks (U+201C or U+201D) and the U+2028 line separator;
  - the Visual Basic initializer `Shared+Sub+New` followed later by `HttpContext.Current.Response` (IIS logs spaces as `+`), and the wrapper tail `Sub+R(__ctrl)`, `#Const+P=1`, `#EndIf`;
  - 7 or 8 `/.../` segments, then `Windows/WinSxS/<folder containing aspnet_webadmin_b03f5f7f11d50a3a>/default.aspx`; the folder suffix changes with the OS build, so match only the constant parts;
  - backslash traversal in the query string, a literal question mark inside the logged path, or a query string such as `x`;
  - several requests within one second with the same payload and different WinSxS folder names, typically 404 then 200;
  - GET paths naming an `o_` file of six lowercase letters or digits plus `.txt` (the loader's read-back), payload requests with no User-Agent, and padding-only paths of 250 to 298 characters.

  For higher fidelity Huntress requires both sides of the request: the compiler-breakout characters (a typographic quote followed by U+2028) and legacy path traversal toward an ASP.NET page. Huntress relays SANS ISC reporting of the same template running commands taken from an `X-Cmd` request header. Do not rely on status codes or response time: in one log 66 of 128 exploit requests returned 500 and 47 returned 200, and a 404 or 400 on a crafted path does not show that a server is patched.
- **Fidelity:** not stated. Huntress says a request-layer hit shows an attempt, not success, and should be correlated with host telemetry ([D-10](#d-10-iis-worker-reads-the-winsxs-carrier-event-4663), [D-02](#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands)).
- **Known false positives:** none reported; Huntress's honeypot shows vulnerability scanners sending the same template (their checks make the server reply only with `NEMESIIS-RCE`, a per-scan token and the server name).
- **Gaps and evasions:** Huntress says an attacker can change the cookieless token, response marker, nonce, User-Agent and WinSxS build. Huntress's description of the path start names U+201D, but the literal in its IOC table renders as an ASCII double quote in both verbatim copies we hold: match the encoded and decoded U+201C/U+201D and the ASCII quote. Custom headers such as `X-Cmd` vary in case and are absent from default IIS logs.
- **Clusters:** none (public exploit template used by many unattributed sources)
- **CVE:** CVE-2026-142748

## Process (EDR / Sysmon)

### D-02: IIS worker starts compiler pairs, exploit checks and discovery commands

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (original publication; Updates #2 and #7 context; Post-exploitation behavior; IOC table)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with full command line and parent image (Sysmon Event 1, or Security Event 4688 with command-line auditing enabled).
- **Logic:** with `w3wp.exe` as parent or ancestor, alert on:
  - `vbc.exe` started in pairs (Huntress saw 182 `vbc.exe` processes for 91 compile events);
  - `cmd.exe` redirecting output to `C:\Windows\TEMP\o_<six letters or digits>.txt` (the two-request loader), or a bare `cmd /c echo NEMESIIS-RCE:... & whoami`, with `whoami.exe`, `ipconfig.exe`, `tasklist.exe`, `NETSTAT.EXE`, `net.exe` or `ROUTE.EXE` beneath it;
  - `whoami.exe` or `HOSTNAME.EXE` as a direct child of `w3wp.exe`;
  - arithmetic canaries: `set /a` on an 8-digit number minus 1 (for example `set /a 12345678-1`), `set /a` on two 4-digit numbers added (for example `set /a 1234+5678`) with output redirected to a randomly named `.txt` in a `Windows\Temp` directory, `echo RCE:&set /a`, and `whoami > C:\Windows\Temp\KB<digits>.tmp`;
  - the strings `NEMESIIS`, `__NEM_`, `NEMESIIS-RCE`, `NEMESIIS-CMD-BEGIN` or `NEMESIIS-CMD-END` anywhere in the `w3wp.exe` process tree (Huntress calls the first two AI pentesting framework indicators);
  - other unexpected children: PowerShell, `cmd.exe`, script hosts and living-off-the-land tools (for example `certutil.exe` fetching GodPotato).
- **Fidelity:** not stated.
- **Known false positives:** normal ASP.NET dynamic compilation also starts `vbc.exe` from `w3wp.exe`; Huntress says compilation alone is normal or low-confidence activity. Web applications that legitimately shell out to `cmd.exe`.
- **Gaps and evasions:** the public marker-only PoC runs entirely inside `w3wp.exe` and starts no child process, and in-memory loaders such as `m15.dll` ([C-03](clusters/C-03-m15-machinekey-stealer.md)) need none; Huntress says the absence of a child process does not rule out exploitation. Markers, file names and arithmetic are attacker-chosen.
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-03: ASP.NET machine-key discovery from the IIS worker (process creation)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #5 and Detection Guidance: Update 12/10); rule `proc_creation_win_iis_machine_key_discovery.yml` in [gist 9ac8b024, revision 7209603e](https://gist.githubusercontent.com/4ndr3w6/9ac8b0249887553f91ec4e781089bb69/raw/7209603e3d7d4d8ed289f6345344e79670f1c3d2/proc_creation_win_iis_machine_key_discovery.yml) by Andrew Schwartz (Huntress); upstream contribution [SigmaHQ PR #6750](https://github.com/SigmaHQ/sigma/pull/6750) (open, not merged, on 2026-12-13)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** process creation with `ParentImage`, `Image`, `OriginalFileName` and `CommandLine` (Sysmon Event 1; Security 4688 lacks `OriginalFileName`).
- **Logic:** parent ends in `\w3wp.exe` and the child is one of: `reg.exe` (or `cmd.exe` running `reg`) with `Microsoft\ASP.NET` in the command line; `find.exe` or `findstr.exe` (or `cmd.exe` running them) with `machineKey`, `validationKey` or `decryptionKey`; `appcmd.exe` listing the `machineKey` config section; `aspnet_regiis.exe` with `-pd` or `-pdf` on `system.web/machineKey`; PowerShell or pwsh with `AutoGenKey`, `decryptionKey`, `machineKey`, `Microsoft\ASP.NET` or `validationKey`. The `findstr` web-root search Huntress saw in Update #1 (`connectionString ... machineKey EncryptionKey DecryptionKey ...`) falls inside this logic. Huntress's own confidence rating (not a validation): this process detection alone high, the registry rule [D-12](#d-12-aspnet-auto-generated-machine-key-registry-access-event-4663) alone medium, both from the same process ID critical.
- **Fidelity:** not stated: Huntress describes no validation of this rule against data.
- **Known false positives:** per the rule, legitimate IIS application functionality or authorized testing that runs administrative tooling from `w3wp.exe`, and a search of the Windows cryptographic key store from `w3wp.exe`.
- **Gaps and evasions:** Huntress says the Windows key-store folders `Crypto\RSA\MachineKeys` and `Crypto\DSS\MachineKeys` are excluded from this analytic, but the rule's `machineKey` substring also matches those paths (Sigma `contains` ignores case), which the rule lists as a false positive instead. Code running inside `w3wp.exe` (the NemesIIS payload itself, or `m15.dll`) can read keys through .NET without starting a process. Huntress says machine-key discovery alone should not be attributed to NemesIIS; the preceding request, carrier read, compiler activity or `NEMESIIS` markers provide that.
- **Clusters:** none (the machine-key searches in Update #5 are unclustered; the in-memory [C-03](clusters/C-03-m15-machinekey-stealer.md) stealer is not matched, see gaps)
- **CVE:** CVE-2026-142748

### D-04: Device Health scheduled task runs MSBuild as SYSTEM, then stops databases (Sorry loader)

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 and IOC table)
- **Rule text:** none published; Huntress gives regexes in its IOC table, summarized here.
- **Log source, fields and prerequisites:** process creation with command line, user and parent (Sysmon Event 1 or Security 4688 with command lines). Task registration is also visible in Security Event 4698 (needs Audit Other Object Access Events) and the TaskScheduler Operational log.
- **Logic:** the sequence Huntress saw across multiple incidents:
  1. `schtasks.exe /Create /XML` importing `C:\ProgramData\DeviceHealth_<10hex>\task.xml`, registering `\Microsoft\Windows\DeviceHealth\D<10hex>` (regex `\Microsoft\Windows\DeviceHealth\D[0-9a-f]{10}`);
  2. 64-bit `MSBuild.exe` running as SYSTEM with `/nologo /v:q /nr:false /m:1` and `C:\ProgramData\DeviceHealth_<10hex>\project.xml` as its only argument;
  3. `csc.exe` reading a command file from a randomly named folder under `C:\Windows\TEMP`, then `cvtres.exe` (C# compilation by the inline task);
  4. `schtasks.exe /Delete /TN \Microsoft\Windows\DeviceHealth\D<10hex> /F`;
  5. SYSTEM running `net stop MSSQLSERVER` and `wmic.exe service where "name like 'mssql%'" call stopservice` (and the same for `mysql%`), plus a check of whether the server is domain-joined, before files are renamed to `.sorry`.
- **Fidelity:** not stated.
- **Known false positives:** MSBuild on build servers and developer machines (not normally as SYSTEM with a project under `C:\ProgramData\DeviceHealth_`); database maintenance that stops SQL services.
- **Gaps and evasions:** the folder, task names and MSBuild switches are attacker-chosen; the MSBuild inline-task technique itself is generic. Huntress notes the loader swallows errors, so a failed step can leave artifacts behind (useful for hunting).
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md)
- **CVE:** CVE-2026-142748

### D-05: Encoded PowerShell launches an embedded Python from EdgeComponentStaging (EtherHiding backdoor)

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #4 and IOC table)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with command line (Sysmon Event 1 or 4688), PowerShell Script Block Logging (Event 4104) to see `IEX`, and file creation (Sysmon Event 11) for the Startup folder; scheduled-task registration (4698 or TaskScheduler Operational).
- **Logic:** encoded PowerShell using `IEX` that starts a Python 3.11.7 interpreter from `%TEMP%\EdgeComponentStaging\`, which runs a randomly named script through `pythonw`; persistence through `%Startup%\MicrosoftEdgeUpdate.cmd`, a randomly named `<8hex>_svc.cmd` file and a scheduled task named `MicrosoftEdgeUpdateTask<4hex>`.
- **Fidelity:** not stated.
- **Known false positives:** legitimate Microsoft Edge update tasks also start with `MicrosoftEdgeUpdateTask` (our note). Requiring exactly four hex characters after that prefix narrows the match (our note, untested); a legitimate task that happens to be named that way remains the false-positive driver.
- **Gaps and evasions:** Huntress publishes no script hash, smart-contract address or C2, so the backdoor's network side cannot be matched; folder and file names can change.
- **Clusters:** [C-02](clusters/C-02-etherhiding-python-backdoor.md)
- **CVE:** CVE-2026-142748

## File

### D-06: Generated VB source and compiled PoC assembly in Temporary ASP.NET Files (YARA)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Static artifact detection, from Update #2); `nemesiis_vb_codedom_source.yar` in [gist d9fbb54f, revision 1f914c19](https://gist.githubusercontent.com/4ndr3w6/d9fbb54f63a38c32ba7817ac47c531b8/raw/1f914c19693f9cdfedebb87b54cb10fb405637e0/nemesiis_vb_codedom_source.yar) by Andrew Schwartz (Huntress)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** YARA over preserved files from the code-generation directory (`C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Temporary ASP.NET Files\`, the 32-bit `Framework` equivalent, or a custom `tempDirectory`). The files are short-lived: Sysmon Event 23 with archiving keeps deleted copies.
- **Logic:** three rules. (1) Generic breakout: generated VB source under 5 MB with `#ExternalSource(`, `Shared Sub New`, `HttpContext.Current.Response`, a WinSxS path, `aspnet_webadmin`, `default.aspx`, at least two of the repair statements (`#If P=0`, `Sub R(__ctrl)`, `#Const P=1`, `#EndIf`) and U+2028 with a typographic quote, in UTF-8 or UTF-16LE. (2) Source generated by the public dinosn PoC: `Shared Sub New`, `Dim r=HttpContext.Current.Response`, the split marker `NEMESIIS-R` + `CE:`, `System.Environment.MachineName`, `X-NemesIIS`, `r.Flush`, `r.End`. (3) A .NET PE with CLR metadata compiled from that PoC: `NEMESIIS-R`, `CE:` and `X-NemesIIS` (UTF-16), `MachineName`, `HttpResponse`. The rule metadata rates the rules high confidence.
- **Fidelity:** untested (vendor says): Huntress says the YARA rules are not yet validated and remain high-confidence candidates until tested against artifacts from a successful marker-only PoC run.
- **Known false positives:** copies of the PoC or detection tests in source repositories or analysis directories; Huntress says to read a match by its file location.
- **Gaps and evasions:** rules 2 and 3 fingerprint only the public marker payload, which attackers can change; rule 1 depends on the published breakout structure. YARA only scans files that still exist or were preserved. Rules 2 and 3 reference the PoC on its moving `main` branch, while the report pins commit `748e75973cd62a93e1eead398acc07a605c7d42d`.
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-07: Sorry loader staging files and encryption artifacts

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 and IOC table)
- **Rule text:** none published; Huntress gives regexes in its IOC table, summarized here.
- **Log source, fields and prerequisites:** file creation and deletion (Sysmon Events 11 and 23), or Security Event 4663 with write SACLs on `C:\ProgramData` and `C:\Windows\Temp`.
- **Logic:** code in the IIS worker writing `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (regex `nemesis_url-main_[0-9]+.txt`); creation of `C:\ProgramData\DeviceHealth_<10hex>\` holding `payload.dat`, `project.xml` and `task.xml`, and of `C:\ProgramData\DeviceHealth_marker_<10hex>.txt` (regex `DeviceHealth_marker_[0-9a-f]{10}.txt`); then mass renames to `.sorry` (IIS logs become `log.sorry`), temporary `.tmpab` and `.tmpac` names, and `README.md` ransom notes written across directories.
- **Fidelity:** not stated.
- **Known false positives:** `README.md` is a common file name; the `DeviceHealth_` folder names are not known to be used legitimately (our note).
- **Gaps and evasions:** the loader deletes `payload.dat`, `project.xml`, `task.xml` and the staging folder; names are attacker-chosen.
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md)
- **CVE:** CVE-2026-142748

### D-08: Keyed `_vti_` webshells in writable IIS subfolders

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #4, Post-exploitation behavior, IOC table)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** file creation under web roots (Sysmon Event 11, or 4663 with write SACLs on the web root).
- **Logic:** new `.aspx` files named `_vti_` plus six hex characters in the IIS subfolders `aspnet_client`, `system_web`, `Config` or `App_Start`, after the attacker checked which folders it could write to. More broadly, Huntress advises looking for new or modified `.aspx`, `.ashx` or `.config` files and unexpected assemblies written by the application-pool identity.
- **Fidelity:** not stated.
- **Known false positives:** deployments that write ASPX files into these folders.
- **Gaps and evasions:** file names are configurable; Huntress also reports in-memory webshells and fileless loaders that leave no file. The webshells survive patching and IIS restarts.
- **Clusters:** none (see [clusters/README.md](clusters/README.md#unclustered-activity))
- **CVE:** CVE-2026-142748

## Network

### D-09: Sorry encryptor beacon with a spoofed Google Host header

- **Origin:** derived by bot (untested)
- **Sources:** derived from [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 payload analysis)
- **Rule text:** none (plain-language logic below).
- **Log source, fields and prerequisites:** network sensor or proxy HTTP logs with destination IP, Host header, URI and User-Agent (for example Zeek `http.log`); firewall or flow logs for the IP.
- **Logic:** a plaintext HTTP `GET /favicon.ico` whose Host header is `google[.]com` but whose destination IP is not a Google address, with a User-Agent that begins `Chrome-` (real Chrome User-Agents begin `Mozilla/5.0`); or any connection to 198.211.104[.]54. Checked against the one reported variant (Huntress's sample); no other variants are reported.
- **Fidelity:** untested
- **Known false positives:** expected drivers: tools or proxies that fetch favicons with a Google Host header through a non-Google IP (for example a forward proxy, where the destination IP is the proxy); outdated lists of Google address ranges.
- **Gaps and evasions:** the port was not recovered, so do not filter by port; Huntress's own analyst marks the meaning of the User-Agent as inference; the operator can change Host, path, User-Agent and IP.
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md)
- **CVE:** CVE-2026-142748

## Windows Security events

### D-10: IIS worker reads the WinSxS carrier (Event 4663)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (High-fidelity carrier access, Required auditing, Validation result; from Update #2); `win_security_exploit_cve_2026_142748_winsxs_carrier_read.yml` in [gist f145c029, revision c119793a](https://gist.githubusercontent.com/4ndr3w6/f145c029cba3dadc64c6caeb9c4357f1/raw/c119793a2b0a61c0ed3dbc41f20327fe686c8801/win_security_exploit_cve_2026_142748_winsxs_carrier_read.yml) by Andrew Schwartz (Huntress)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** Security Event 4663. Not logged by default: enable Audit File System (Success) and add a ReadData (Success) SACL to the `aspnet_webadmin` `default.aspx` files under `%SystemRoot%\WinSxS`. The SACL only records access; it does not change permissions.
- **Logic:** Event 4663, object type File, `AccessList` containing `%%4416` (ReadData), process `\Windows\System32\inetsrv\w3wp.exe` or `\Windows\SysWOW64\inetsrv\w3wp.exe`, object name containing `\Windows\WinSxS\` and `aspnet_webadmin` and ending in `\default.aspx`. Huntress says to match `%%4416` rather than requiring `AccessMask` to equal `0x1`, because Windows can combine ReadData with other rights. The Sigma rule is level medium; Huntress calls a carrier read by `w3wp.exe` high-confidence carrier access.
- **Fidelity:** high: Huntress validated the SACL, audit configuration and rule logic on a vulnerable lab host with a benign IIS canary that read the carrier without exploiting NemesIIS, so the validation covers the telemetry, not a real exploit.
- **Known false positives:** an administrator publishing or testing the legacy ASP.NET Web Administration Tool; Huntress says to document the site, administrator and reason before closing such an alert.
- **Gaps and evasions:** only exploits that use this carrier page are seen. Huntress says the attacker can pick the WinSxS build, so every `aspnet_webadmin` `default.aspx` copy needs the SACL, and copies added by later servicing need it too (our note). A hit shows the request reached the carrier, not that injected code ran: correlate with [D-11](#d-11-carrier-read-followed-by-aspnet-code-generation-event-4663-or-sysmon).
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-11: Carrier read followed by ASP.NET code generation (Event 4663 or Sysmon)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Correlating ASP.NET compilation, Recording compiler writes, Correlating with Sysmon); `aspnet_codegen_file_write_4663.yml` and `nemesiis_carrier_then_codegen_4663.yml` in [gist f145c029, revision c119793a](https://gist.githubusercontent.com/4ndr3w6/f145c029cba3dadc64c6caeb9c4357f1/raw/c119793a2b0a61c0ed3dbc41f20327fe686c8801/nemesiis_carrier_then_codegen_4663.yml) ([code-generation rule](https://gist.githubusercontent.com/4ndr3w6/f145c029cba3dadc64c6caeb9c4357f1/raw/c119793a2b0a61c0ed3dbc41f20327fe686c8801/aspnet_codegen_file_write_4663.yml)) by Andrew Schwartz (Huntress)
- **Rule text:** not copied: the gist states no license. Use the links above.
- **Log source, fields and prerequisites:** Security Event 4663 with Audit File System (Success) and inheritable WriteData and AppendData (Success) SACLs on the code-generation directories, plus the [D-10](#d-10-iis-worker-reads-the-winsxs-carrier-event-4663) prerequisites. Sysmon alternative: Events 1, 11 and 23 (with archiving) on the same directories.
- **Logic:** the code-generation rule matches 4663 with `%%4417` (WriteData) or `%%4418` (AppendData) by `w3wp.exe` or the v4.0.30319 `vbc.exe` on `App_Web_*.dll`, `.vb`, `.cmdline` or `.rsp` files under the default `Temporary ASP.NET Files` directories. The correlation rule fires when a carrier read is followed by such a write within 10 seconds on the same `Computer` and `SubjectLogonId` (not the same PID, because the worker and the compiler differ). The Sysmon version Huntress describes: carrier read, then `w3wp.exe` starting `vbc.exe` (Event 1), generated source or `App_Web_*.dll` created (Event 11) and deleted (Event 23), within about ten seconds on one host. The correlation rule is Sigma level critical and Huntress calls the sequence a critical correlation; the code-generation rule alone is level medium.
- **Fidelity:** untested (vendor says): Huntress says the compilation correlation is not yet validated and remains a high-confidence candidate until tested against artifacts from a successful marker-only PoC run.
- **Known false positives:** an administrator deliberately compiling the legacy Web Administration Tool through IIS while the carrier SACL is enabled; code generation alone is normal ASP.NET behavior.
- **Gaps and evasions:** the correlation references the rule name `nemesiis_winsxs_carrier_read_4663`, but the carrier-read rule in the gist declares no `name` (only a title and id), so the correlation may not resolve until one is added (our reading of the Sigma correlation format). The code-generation rule covers only the default v4.0.30319 directories, not a custom `tempDirectory`. Requests the server rejects produce no compile.
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-12: ASP.NET auto-generated machine key registry access (Event 4663)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Detection Guidance: Update 12/10); `win_security_aspnet_autogenkeys_registry_access.yml` in [gist 9ac8b024, revision 7209603e](https://gist.githubusercontent.com/4ndr3w6/9ac8b0249887553f91ec4e781089bb69/raw/7209603e3d7d4d8ed289f6345344e79670f1c3d2/win_security_aspnet_autogenkeys_registry_access.yml) by Andrew Schwartz (Huntress)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** Security Event 4663 with Audit Registry (Success) and a Query Value and Enumerate Subkeys (Success) SACL on the ASP.NET `AutoGenKeyV4` and `AutoGenKeys` registry keys.
- **Logic:** Event 4663, object type Key, `AccessList` containing `%%4416` (query key value) or `%%4419` (enumerate subkeys), by `powershell.exe`, `pwsh.exe` or `reg.exe`, on an object name containing `\Microsoft\ASP.NET\` and `AutoGenKey`. Huntress observed `reg.exe query` of `...\Microsoft\ASP.NET\...`, `...\AutoGenKeyV4` and `...\AutoGenKeys /s`. Huntress's own confidence rating (not a validation): registry access alone medium, critical when matched with [D-03](#d-03-aspnet-machine-key-discovery-from-the-iis-worker-process-creation) on the same process ID.
- **Fidelity:** not stated: Huntress describes no validation of this rule against data.
- **Known false positives:** an administrator or diagnostic tool inspecting machine-key configuration.
- **Gaps and evasions:** reads by code running inside `w3wp.exe` (for example an in-memory stealer such as `m15.dll`) are not by `reg.exe` or PowerShell and are not matched; keys defined in `web.config` or `machine.config` are not in the registry (see D-03).
- **Clusters:** none (the machine-key searches in Update #5 are unclustered; the in-memory [C-03](clusters/C-03-m15-machinekey-stealer.md) stealer is not matched, see gaps)
- **CVE:** CVE-2026-142748

## Registry

_No entries yet._

## Vendor product coverage

### D-13: Product and WAF coverage named by Huntress

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Mitigation Guidance, Updates #7 and #8)
- **Rule text:** none published; signature and rule names are not given.
- **Log source, fields and prerequisites:** the named products.
- **Logic:** Huntress Ransomware Canaries fired when `MSBuild.exe` ran the Sorry loader's project files (Update #8). Huntress Managed AV detects all Defender signatures that Microsoft shared in its 2026-12-11 blog, plus SharePoint compromise activity, cryptominers, webshells, command-line execution and GodPotato (Update #7). Akamai, Cloudflare and Microsoft (Azure WAF custom rules) have WAF rules for known exploitation patterns, and Microsoft suggests an Azure Front Door custom WAF rule as interim cover; Huntress calls these temporary cover, not a patch. Corelight's detections and Akamai's rule use the same Unicode characters as [D-01](#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs).
- **Fidelity:** not stated.
- **Known false positives:** none reported.
- **Gaps and evasions:** Huntress lists no signature names; WAF coverage depends on the request reaching the WAF (Huntress saw payloads over both HTTPS and plain HTTP).
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md) (Ransomware Canaries)
- **CVE:** CVE-2026-142748
