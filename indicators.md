# Indicators

> Generated from `indicators.csv` by `scripts/build.py`. Do not edit by hand.
> All values are defanged. The raw values live in `indicators.csv`.

## Summary

| Type | Distinct indicators |
| --- | --- |
| ipv4 | 39 |
| domain | 10 |
| url | 30 |
| ip_port | 14 |
| sha256 | 28 |
| sha1 | 2 |
| md5 | 4 |
| file_path | 34 |
| file_name | 33 |
| scheduled_task | 9 |
| registry_key | 3 |
| mutex | 1 |
| http_header | 21 |
| user_agent | 7 |
| tox_id | 1 |
| crypto_key | 1 |
| dotnet_module | 3 |
| command_line | 34 |
| other | 11 |

| Cluster | Distinct indicators |
| --- | --- |
| C-01 | 57 |
| C-02 | 4 |
| C-04 | 3 |
| C-05 | 17 |
| C-06 | 19 |
| C-07 | 6 |
| C-08 | 4 |
| C-09 | 10 |

## Bulk lists

Full lists are in [indicators-bulk.csv](indicators-bulk.csv).

| Source | Rows | Report date |
| --- | --- | --- |
| [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) | 6 | 2026-12-12 |

## ipv4

### `104.248.167[.]239`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `129.226.91[.]205`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names 129.226.91[.]205:8081 as a PowerShell reverse shell endpoint on a domain controller. Hosting not stated.

### `143.198.171[.]155`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source, payload_host; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 2 runs of the same loader kit against IIS sensors on 2026-12-12 (06:25 and 09:27 UTC), each carrying hxxp://143.198.171[.]155/hello.png, its own address, in a random `X-` header; the same URL was also carried by the 2 runs from 64.225.113[.]131 through 11:43 UTC (so last seen is the last run naming it); Lupovis calls it the payload host but did not fetch the payload, so that rests on the URL (our reading); Lupovis does not know what the payload delivers. Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-12T06:25Z; last seen 2026-12-12T11:43Z

### `149.104.111[.]71`

type: ipv4 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: payload_host, c2; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant D): serves the loader script `x` and `nw.exe` (TDGate) and receives the loader's victim report at `/hit`; Field Effect advises blocking it. Hosting not stated.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the script `x` and `nw.exe`. Hosting not stated.

### `154.201.91[.]13`

type: ipv4

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: scanner; first-hand, confidence medium; Lupovis sensor network: sent only `GET /`, with user agent `nemesiis-cve-2026-142748-c/1.0`, to Confluence, Danfoss and F5 sensors on 11, 12 and 13 December and never went past the check; Lupovis calls it a NemesIIS checker. Hosting not stated by Lupovis; Cloud Innovation address space per our lookup (AFRINIC RDAP, 2026-12-14).; first seen 2026-12-11; last seen 2026-12-13
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: at 07:02 UTC on 2026-12-11 this address, with user agent `nemesiis-cve-2026-142748-c/1.0`, exploited the server and installed a GX bot implant, a different kit from the Sorry loader (Lupovis). No implant hash or C2 is given. Hosting not stated by Lupovis; Cloud Innovation address space per our lookup (AFRINIC RDAP, 2026-12-14).; first seen 2026-12-11T07:02Z

### `168.144.137[.]247`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Unit 42 IOC table for Sorry ransomware delivered through NemesIIS (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): exploit source of the 2026-12-12 Sorry intrusion. Hosting not stated in the text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 3 runs of the loader kit against SharePoint, IIS and Ivanti service management sensors on 2026-12-13 between 08:25 and 10:49 UTC, each still pointing at hxxp://198.211.104[.]54/data.js (Lupovis's key findings say until 10:50). Lupovis calls it the server that infected the public Exchange case. Lupovis: a DigitalOcean droplet in Singapore with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-13T08:25Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: source of the 57 exploit requests at 04:30 UTC on 2026-12-12 that carried the payload URL in header `X-ATOUXL` (a DigitalOcean server in Lupovis's retelling); the first `.sorry` file appeared about 7 seconds after the first request.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `169.197.142[.]15`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `179.43.175[.]22`

type: ipv4

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant E, one server): address behind 179[.]43[.]175[.]22[.]nip[.]io, which served `avkiller_2d.zip` and `v8agent.exe`; Field Effect advises blocking it. Hosting not stated.

### `180.71.194[.]241`

type: ipv4 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): payload server that a detached PowerShell command contacted on port 1999 with its address written as the decimal number 3024601841, so searches for the dotted address miss it; Field Effect advises blocking it and investigating historical connections. Hosting not stated.

### `194.36.178[.]241`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a), including `ftp://194.36.178[.]241/upsupx3.txt`, which has no row because the `url` type is http(s) only. Vantage not stated; hosting not stated.

### `198.211.104[.]54`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (sample analysis): beacon target of the encryptor's SendInfo routine, which sends a raw HTTP `GET /favicon.ico` with a spoofed `Host: google[.]com` and a User-Agent beginning `Chrome-`. The port was not recovered; the author calls the idea that host data or key material rides in the User-Agent their own inference. Hosting not stated by Huntress; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: payload_host, c2, exploit_source; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, network capture): IOC table says payload host and encryptor communication, also an exploit source. It served `data.js` (hxxp://198.211.104[.]54/data.js), the encryptor beacons progress to it as `/favicon.ico` requests with status, host name and user name in the User-Agent, and on 2026-12-13 the exploit requests of what Unit 42 calls the Sorry operator came directly from it. Hosting not stated in the text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source, payload_host; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 6 runs of the 57-request loader kit against IIS, Ivanti service management and SharePoint sensors, 2026-12-11T22:18Z to 2026-12-12T22:04Z, each carrying its own payload URL hxxp://198.211.104[.]54/data.js in a random `X-` header; the same URL was also carried by the 3 runs from 168.144.137[.]247 through 2026-12-13T10:49Z (so last seen is the last run naming it); Lupovis calls it the payload host; it did not fetch the payload, so that rests on the URL and the public case (our reading). Lupovis reads its 04:51 run, 21 minutes into the public infection, as the operator spraying while the Exchange server was being encrypted (Lupovis's reading). Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-11T22:18Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: payload_host; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: on 2026-12-12 at 04:30 UTC the server fetched hxxp://198.211.104[.]54/data.js after a NemesIIS request from a DigitalOcean server (168.144.137[.]247), before Sorry ransomware ran; r3nzsec's diagram shows the loader pointing at this address. Not this source's own sighting.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `211.167.49[.]15`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `23.166.88[.]129`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `23.166.88[.]228`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `23.166.88[.]28`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `23.166.88[.]6`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): sent at 2026-12-09T08:56Z a probe whose injected code runs entirely inside `w3wp.exe`, starts no child process and adds an `X-Marker` response header with a random value; sent over HTTP (HTTP 200) and over HTTPS 44 seconds later (HTTP 500, which does not show the code failed). Field Effect advises blocking it but matching on request patterns, since source addresses change between operators. A check only, with no payload reported (our reading). Hosting not stated.; first seen 2026-12-09T08:56Z

### `38.102.85[.]181`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): host associated with `Invoke-ConPtyShell` interactive reverse-shell activity. Huntress does not give its exact role (our reading: likely the reverse-shell endpoint). Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): Invoke-ConPtyShell host. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `38.107.226[.]234`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `38.114.120[.]119`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Field Effect reports the same address (its own row).
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): at 2026-12-09T09:47Z sent `cmd /c echo NEMESIIS-RCE:88s49DGP-%USERNAME%&whoami` to several WinSxS folder paths; 404s for absent builds, HTTP 200 for the installed one, which ran the command. Field Effect advises blocking it. A check only, with no payload reported (our reading). Hosting not stated.; first seen 2026-12-09T09:47Z

### `38.143.66[.]60`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `38.33.137[.]165`

type: ipv4 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: payload_host, c2; first-hand, confidence medium; Rapid7 (telemetry from impacted customers, "some environments"; Rapid7 acquired and analysed the scripts and beacon): serves the PowerShell loader on port 30858 and is the beacon C2 on port 21053 (per its configuration). Rapid7's prose garbles the defanged address as `38[.]33[.1]37[.]165`; the IOC list and configuration give 38.33.137[.]165. Hosting not stated.

### `38.75.137[.]171`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `38.91.106[.]108`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `38.91.107[.]112`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. The versions archived on 2026-12-10 and 2026-12-11 spell it `38.91.107.[.]112` (a defanging typo, our reading).

### `43.240.222[.]129`

type: ipv4

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence medium; Lupovis lists it among the indicators of researcher r3nzsec's Exchange trap case, with ports 8181 and 1999, and never saw it itself; Lupovis gives no role, activity or date: an attacker-run service in that case is our reading. Hosting not stated; Inner Mongolia Ruitong Network Technology address space per our lookup (APNIC RDAP, 2026-12-14).

### `45.248.9[.]172`

type: ipv4

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): staging server that `certutil.exe` started under `w3wp.exe` tried to download executables from, for execution from `C:\Windows\Temp` (blocked by an endpoint policy on servers Field Effect monitors); Field Effect later retrieved `cve.exe` from it and advises blocking it. Hosting not stated.

### `45.39.198[.]18`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress (victim telemetry): source host of the PowerShell loader `install.ps1`, whose C2 hostname is c05[.]45-39-198-18[.]sslip[.]io. Listed twice in the IOC CSV. Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): source of the PowerShell loader `install.ps1`. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `45.86.68[.]64`

type: ipv4 · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): host of `1.ps1`, which an encoded PowerShell command wrapped in the `NEMESIIS-END` output format tried to download and run in memory at multiple organisations within minutes on 2026-12-10; Field Effect advises blocking it. Hosting not stated.; first seen 2026-12-10
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11, not in the report): source of `1.ps1` (SHA-256 802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9). Vantage not stated; hosting not stated.

### `64.225.113[.]131`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 2 runs of the same loader kit against IIS sensors on 2026-12-12 (10:09 and 11:43 UTC), each pointing at hxxp://143.198.171[.]155/hello.png. Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-12T10:09Z; last seen 2026-12-12T11:43Z

### `64.227.29[.]56`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `67.220.7[.]79`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence low; Rapid7 IOC list, under "Threat actor source IP addresses", from 2026-12-09 (vantage not stated). On 2026-12-11 Rapid7 corrected the entry to 67.220.72[.]79. Hosting not stated.; WITHDRAWN 2026-12-11: corrected to 67.220.72[.]79

### `67.220.72[.]79`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Rapid7 added it on 2026-12-11 as a correction of 67.220.7[.]79.

### `67.220.73[.]34`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `67.220.85[.]202`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `68.164.5[.]119`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `68.168.29[.]21`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `68.168.29[.]23`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.

### `85.155.14[.]17`

type: ipv4

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: code execution and a hunt for secrets (`web.config`, `.env`, `secrets.json`, `set`) from this address at 00:47 UTC on 2026-12-12, before the Sorry attack; Lupovis does not tie it to the Sorry run and never saw the address itself. Hosting not stated; SolidCore Hosting LTD address space per our lookup (RIPE RDAP, 2026-12-14).; first seen 2026-12-12T00:47Z

### `91.224.92[.]155`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

## domain

### `179[.]43[.]175[.]22[.]nip[.]io`

type: domain

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry, Variant E, one server): download host of a PowerShell script that `cmd.exe` ran under `w3wp.exe`. A nip[.]io wildcard-DNS name that resolves to the address in its label, 179.43.175[.]22 (our note): block the full hostname, not `nip[.]io`.

### `888317[.]xyz`

type: domain · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence high; Field Effect (sample analysis): TDGate command-and-control domain, port 443, in the configuration block of `nw.exe`.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; relayed, confidence medium; Field Effect credits Blackpoint Cyber with reporting this domain as TDGate's command-and-control server (IOC table; vantage not stated); Field Effect also found it in `nw.exe`.

### `c05[.]45-39-198-18[.]sslip[.]io`

type: domain

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): C2 hostname of the `install.ps1` loader. An sslip[.]io wildcard-DNS name that resolves to the address in its label, 45.39.198[.]18 (our note): block the full hostname, not `sslip[.]io`.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): C2 of the `install.ps1` loader. An sslip[.]io wildcard-DNS name (our note): block the full hostname.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `d[.]yuetu[.]xin`

type: domain

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence medium; Lupovis lists it among the indicators of researcher r3nzsec's Exchange trap case and never saw it itself; Lupovis gives no role (hence `other`), activity or date: attacker-run infrastructure in that case is our reading, which is why it is `safe_to_block` yes.

### `filebin[.]net`

type: domain · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence low; Field Effect (victim telemetry): public file-sharing service that hosted the `nemesiis2026` scripts; Field Effect advises alerting on unexpected requests from IIS servers to it. A shared platform, so generic; part of the C-07 activity, left untagged.

### `google[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: spoofed_host; first-hand, confidence low; Huntress (sample analysis): Host header value the encryptor's beacon forges in its raw HTTP request to 198.211.104[.]54. A legitimate parent platform: never block it. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

### `gulf[.]moneroocean[.]stream`

type: domain · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: mining_pool; first-hand, confidence low; Field Effect (sample analysis): MoneroOcean mining pool address, port 443, embedded in `nw.exe`. A public pool, not attacker infrastructure; part of the C-05 activity, left untagged because it is generic.

### `kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com`

type: domain · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect relays unnamed researchers (vantage not stated): NukeRAT download host; Field Effect advises looking for outbound connections to it from `w3wp.exe`. Matches Huntress's report (our reading). An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence high; Huntress (victim telemetry, several incidents): Alibaba Cloud OSS bucket host that delivered the open-source NukeRAT red-team C2 framework. An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)

### `td-pool-01[.]f1push-eino[.]workers[.]dev`

type: domain · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence high; Field Effect (sample analysis): Cloudflare Workers host embedded in `nw.exe` that the tool "appears to" contact for its configuration. An attacker-unique host on a shared platform: block the full hostname, not `workers[.]dev`.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: mining_pool; first-hand, confidence high; Huntress (victim telemetry): Cloudflare Workers hostname (path `/pool`) used as the mining pool of a Rust-based third-stage dropper that delivers XMRig and talks to its C2 over WebSockets. An attacker-unique host on a shared platform: block the full hostname, not `workers[.]dev`.

### `watchtowr[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress IOC CSV, no description (vantage not stated). A security-vendor domain: the report only cites watchTowr's NemesIIS research, and Huntress does not say why the CSV lists it (our reading: likely a citation picked up with the IOCs, not attacker infrastructure). Never block it.

## url

### `hxxp://132.243.175[.]158:8008/FinalNimAgent.exe`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `FinalNimAgent.exe` (SHA-256 7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe); Huntress gives no further description.

### `hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `tesst.json` (SHA-256 0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3), the miner configuration that the batch script `f` installs.

### `hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2); Huntress says the batch script `f` installs the `netsrv` miner.

### `hxxp://143.198.171[.]155/hello.png`

type: url · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): payload URL carried in a random `X-` header in 4 runs of the loader kit from 143.198.171[.]155 and 64.225.113[.]131 on 2026-12-12, 06:25 to 11:43 UTC. Going by the code, Lupovis says it is a .NET assembly exposing a class named `D` and the `.png` name is a disguise; Lupovis does not know what it delivers. Vendor spelling hxxp://143.198.171[.]155/hello.png.; first seen 2026-12-12T06:25Z; last seen 2026-12-12T11:43Z

### `hxxp://149.104.111[.]71/hit?h=<any>&u=<any>`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence medium; Field Effect (analysis of the retrieved script `x`, Variant D): victim report carrying the server's computer name and account name, which gives the operator a list of compromised servers. Vendor spelling `h=<computer name>&u=<user name>`.

### `hxxp://149.104.111[.]71/nw.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (analysis of the retrieved script `x`, Variant D): second stage that `x` fetches with `Invoke-WebRequest`, falling back to `certutil.exe`, and saves as `svchost.exe` in the temporary directory.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): URL embedded in the script `x`.

### `hxxp://149.104.111[.]71/x`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant D): script that `w3wp.exe` downloads with `Invoke-RestMethod` and runs in memory with `Invoke-Expression`, started directly with no `cmd.exe` in between; the command builds the URL with PowerShell's format operator (`'http:{0}{0}149.104.111[.]71{0}x'-f[char]47`), which keeps literal slashes out of the request.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the script `x` (SHA-256 92e0ef107b8f1091b57d552075417d246cb2ece5abef48c85da58d63c4bb7bbd), which downloads `nw.exe`.

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/Administrator_svc.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `Administrator_svc.ps1` (SHA-256 1e2d3265e4b6eb47f79a5b0aa7c81e809aece78f302b328054dce44be4e11e96); the CSV's copy of this hash has a stray trailing `A`.

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/EfsRuntime.cs.gz?v=904f2ba6d5a4d7d1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `EfsRuntime.cs.gz` (SHA-256 904f2ba6d5a4d7d1987170f87d21b6d8c2cb32dc17bb2a3576e168ea2fd6dbb9); the `v` parameter is the first 16 characters of that hash (our note).

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/recovery-stage.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `recovery-stage.ps1` (SHA-256 1a7e72ba208a6bf250530ff5b7796fda7aa23fb7db9ddcde0f894675b48529c0).

### `hxxp://180.71.194[.]241:4999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the batch script `f` (SHA-256 3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb).

### `hxxp://193.239.166[.]54:81/ip`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 URL used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated.

### `hxxp://193.239.166[.]54:81/report`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 URL used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated.

### `hxxp://193.239.166[.]54:81/report.php`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 URL used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated.

### `hxxp://193.239.166[.]54:81/upsupx3.txt`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 URL used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated.

### `hxxp://198.211.104[.]54/data.js`

type: url · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, network capture): IOC table says referenced in exploit requests. The injected code reads this payload URL from a custom request header and downloads it; `data.js` is a .NET assembly served as JavaScript that carries the encrypted encryptor and the MSBuild project template. Vendor spelling `hxxp://198.211.104[.]54/data[.]js`.; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): payload URL carried in a random `X-` request header in 9 runs of the loader kit (6 from 198.211.104[.]54, 3 from 168.144.137[.]247), 2026-12-11T22:18Z to 2026-12-13T10:49Z. The injected VB downloads it with `WebClient().DownloadData` and runs it in memory with `Assembly.Load(bytes).CreateInstance("D")`; going by the code, Lupovis says it is a .NET assembly exposing a class named `D`, and the `.js` name is a disguise. Vendor spelling hxxp://198.211.104[.]54/data.js.; first seen 2026-12-11T22:18Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: the server fetched this URL at 04:30 UTC on 2026-12-12 after the exploit request; two `MSBuild.exe` processes then started as SYSTEM and Sorry ransomware encrypted files.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `hxxp://3024601841:1999/c`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): script that `cmd.exe /c start /b powershell -c "iWR -USEb ...|ieX"` downloads and runs in memory, using abbreviated mixed-case aliases; 3024601841 is the decimal form of 180.71.194[.]241.

### `hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa); Huntress says the batch script `f` installs the `netsrv` miner.

### `hxxp://38.33.137[.]165:30858/Wmdrb`

type: url · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Rapid7 (telemetry from impacted customers, "some environments"; Rapid7 acquired and analysed the scripts and beacon): script that PowerShell `(IEX ((new-object net.webclient).downloadstring(...)))` fetched and ran; an obfuscated loader that runs a second-stage PowerShell shellcode runner in memory, which injects a Cobalt Strike beacon. Rapid7 writes the scheme `hxxp[://]` and leaves the address undefanged.

### `hxxp://45.248.9[.]172:8518/image/tools/cve.exe`

type: url

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): file `certutil.exe -urlcache -split -f` tried to save as `C:\Windows\Temp\svc.exe` and run in the same command (attempted, blocked).

### `hxxp://45.39.198[.]18/install.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry) says the loader `install.ps1` was retrieved from 45.39.198[.]18.

### `hxxp://45.86.68[.]64/1.ps1`

type: url · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, 2026-12-10, multiple organisations): script that decoded PowerShell `[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; IEX(New-Object Net.WebClient).DownloadString(...)` runs in memory; Field Effect says the TLS 1.2 setting does nothing for plain HTTP, suggesting a generic loader template, and that the content is recoverable only from script block logging, AMSI or network capture.; first seen 2026-12-10

### `hxxp://59.96.60[.]100:6767/f`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the batch script `f` (SHA-256 3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb).

### `hxxps://179[.]43[.]175[.]22[.]nip[.]io/dl/avkiller_2d.zip`

type: url

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): archive the script downloads, extracts to a random `W<digits>` folder under the temporary directory and runs `zoom.exe` from in a hidden window; Field Effect says the name suggests a tool that disables antivirus and EDR software.

### `hxxps://179[.]43[.]175[.]22[.]nip[.]io/dl/v8agent.exe`

type: url

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): payload the script downloads 60 seconds after starting `zoom.exe`, saves as `C:\ProgramData\winsvc.exe` and runs.

### `hxxps://filebin[.]net/nemesiis2026/<any>.ps1?download=1`

type: url · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): script fetched from the public file-sharing service Filebin, in a folder named for the vulnerability, with `iwr -UserAgent 'curl/8.5.0'`, saved to `C:\Windows\Temp\p.ps1` and run hidden, inside the `NEMESIIS-END` output format; the script name differed on each server and the folder was emptied within hours. Vendor spelling `<name>.ps1`. An attacker-chosen folder on a shared platform: block the folder path, not `filebin[.]net`.

### `hxxps://kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com/svchost.exe`

type: url · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description (vantage not stated): `svchost.exe` on the NukeRAT delivery bucket. Huntress does not say what the file is or which listed hash it matches.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows-stable`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description; the report (victim telemetry, a subset of customers in Update #3) says the Rust miner dropper came from a Cloudflare R2 storage URL, and the IOC table names SHA-256 9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b `agent-windows-stable Rust miner dropper`. An attacker-unique R2 bucket host on a shared platform.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description (vantage not stated): a second file on the Cloudflare R2 bucket that served the Rust miner dropper; Huntress does not describe it.

### `hxxps://un[.]info[.]np/users/app_protected_files/af8edbbd-f352-4266-b02d-8c58c5c2206b/profile/20261294730111.aspx`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): location of the ASPX webshell (SHA-256 99d8cac47b4375cc521d625fdbb3ef80dd735fb0b698c79b5d43dac1fb974820). Huntress does not say whether the site is a compromised legitimate site, which its name suggests (our reading): block the full URL, not the domain.

## ip_port

### `104.243.43[.]115:443`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): private pool for a cryptominer, which we read as attacker-run rather than a public pool. Huntress does not say which miner used it. Hosting not stated.

### `129.226.91[.]205:8081`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry, one incident): PowerShell reverse shell endpoint on a domain controller, where the operator then checked SentinelOne rollback snapshot settings, which Huntress calls a common ransomware precursor. Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): PowerShell reverse shell on a domain controller, where the threat actor "reportedly" checked SentinelOne rollback snapshot settings. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `132.243.175[.]158:8008`

type: ip_port

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): payload source. The same table credits Sophos with `certutil.exe` downloading `finalnimagent.exe` and saving it as `iis2.exe`; Field Effect does not say the two rows are one download. Hosting not stated.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `FinalNimAgent.exe`. Hosting not stated.

### `134.255.225[.]217:8082`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe` and `tesst.json`. Hosting not stated.

### `149.56.17[.]168:8384`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): host serving `Administrator_svc.ps1`, `recovery-stage.ps1` and `EfsRuntime.cs.gz` under one `/t/<64-hex token>/` path; the CSV also lists `/u/` result and status URLs on it. Hosting not stated.

### `180.71.194[.]241:1999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): port of the decimal-address script download (`hxxp://3024601841:1999/c`). Hosting not stated.

### `180.71.194[.]241:4999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/s`. Hosting not stated.
- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `180.71.194[.]241:5999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `180.71.194[.]241:9999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `193.239.166[.]54:81`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated; hosting not stated.

### `38.242.137[.]130:7000`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe`. Hosting not stated.

### `38.33.137[.]165:21053`

type: ip_port · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence medium; Rapid7 beacon configuration (sample analysis): Cobalt Strike 4.4 `windows-beacon_http-reverse_http` C2, given as `Server` 38.33.137[.]165 and `Port` 21053 in separate fields (joined by us). Hosting not stated.

### `45.248.9[.]172:8518`

type: ip_port

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): payload source port of the `certutil.exe` download of `cve.exe` (attempted, blocked). Hosting not stated.

### `59.96.60[.]100:6767`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/f`. Hosting not stated.

## sha256

### `02c0fd66befa3ef31122fa7dcecf43510c1f067e93e43a0427ef98a72bcdecb0`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): `default_jsbg.ashx`, computed by Field Effect from the Base64 in the write command (not from a file recovered on disk).

### `0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `tesst.json` miner configuration served from hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json.

### `1a7e72ba208a6bf250530ff5b7796fda7aa23fb7db9ddcde0f894675b48529c0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `recovery-stage.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `1e2d3265e4b6eb47f79a5b0aa7c81e809aece78f302b328054dce44be4e11e96`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `Administrator_svc.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe. It differs from the `netsrv.exe` served from 134.255.225[.]217:8082 (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2).; VARIANT: SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2 is also served as `netsrv.exe` (Huntress, from 134.255.225[.]217:8082); likely another build of the same miner, not stated by Huntress

### `30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe. It differs from the `netsrv.exe` served from 38.242.137[.]130:7000 (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa).; VARIANT: SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa is also served as `netsrv.exe` (Huntress, from 38.242.137[.]130:7000); likely another build of the same miner, not stated by Huntress

### `3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): batch script `f` that installs the `netsrv` miner and its `tesst.json` config; served from hxxp://180.71.194[.]241:4999/s and hxxp://59.96.60[.]100:6767/f.

### `49802358d111c1e28a9919f50cc3e42f146381ec27bf3135c32035866ff3f377`

type: sha256 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: loader; first-hand, confidence high; Rapid7 (sample analysis): hash of `Wmdrb`, the obfuscated PowerShell loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb, which runs a shellcode runner that injects the C-09 Cobalt Strike beacon.

### `5ca0e85ccae777ee3e0ffcf3588bc7fe03229753f4e9e49331426ef7a28c1257`

type: sha256 · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): a file hosted on the NukeRAT delivery bucket kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com; Huntress does not name the file.

### `64e12790ce9c2034a88f5ab07bbce5ff7f44a0709e06b908a52df239b0ab8cdb`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Field Effect (sample analysis, Variant E): the unsigned `WINMM.dll` from `avkiller_2d.zip` that the signed `zoom.exe` side-loads.

### `651c19579d6448c72974c71e595fd5053e633a4fbd2cf03d8f6eb1814c51cc08`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `payload.dat`, the bundle the SOC pulled from a ransomware incident and broke down into `task.xml`, `project.xml` and the encryptor DLL.; first seen 2026-12-12

### `65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `nms_stage.exe`. Per the CSV its C2 is 194.36.178[.]241 (including `ftp://194.36.178[.]241/upsupx3.txt`) and 193.239.166[.]54:81.

### `79b3b8b1760bb33a4040d6c4c7d23937492cc8805c0ed0d65bd0e942ebfe633d`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-256 of the decrypted 53,248-byte DLL `FileEncryptor20.dll`, the encryptor the loader runs with `Assembly.Load`. It is not written to disk, so expect matches in memory or in decrypted copies, not on disk.; first seen 2026-12-12

### `7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `FinalNimAgent.exe`, served from hxxp://132.243.175[.]158:8008/FinalNimAgent.exe; Huntress gives no further description.

### `802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9`

type: sha256 · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `1.ps1`, from 45.86.68[.]64.

### `848b00a1917641c94c516f7df6f76cd15430067227fdcb8dbefb75645c8f2259`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Field Effect (payload retrieval): `cve.exe`, retrieved by Field Effect from the staging server 45.248.9[.]172; not yet analysed.

### `904f2ba6d5a4d7d1987170f87d21b6d8c2cb32dc17bb2a3576e168ea2fd6dbb9`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `EfsRuntime.cs.gz`, an archive with the source code of a system profiler per the IOC table, served from 149.56.17[.]168:8384.

### `90a17fd47fe1042cd86ae32fba8d9a5ccdef6162578d9c384fe534112700fb64`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `Invoke-ConPtyShell.ps1` from GitHub (antonioCoco), a public interactive reverse-shell tool; a match shows the tool, not NemesIIS activity.

### `92e0ef107b8f1091b57d552075417d246cb2ece5abef48c85da58d63c4bb7bbd`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Field Effect (sample analysis): the Variant D loader script `x`, retrieved from 149.104.111[.]71 and examined without running it.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): script `x`, which downloads `nw.exe`; served from hxxp://149.104.111[.]71/x.

### `9783cdd475c54ec21a035b5035c80329fa14be830c71c7c133de06ed98ad86d8`

type: sha256 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence low; Field Effect (sample analysis, Variant E): `zoom.exe` from `avkiller_2d.zip`, carrying a signature issued to Zoom Video Communications. A legitimate signed binary abused for side-loading: a match shows this Zoom build, not malice.

### `99d8cac47b4375cc521d625fdbb3ef80dd735fb0b698c79b5d43dac1fb974820`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): ancient ASPX webshell. Update #3 says some ASPX web shells placed under web roots are very old, and its Figure 2c caption describes one whose modified date suggests it is 18 years old. An old webshell is very likely publicly circulated (our reading), so a match shows the webshell, not NemesIIS.

### `9a8e9d587b570d4074f1c8317b163aa8d0c566efd88f294d9d85bc7776352a28`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `godpotato-net4.exe`, the public GodPotato privilege-escalation tool (Update #1 saw it in one incident's victim telemetry); a match shows the tool, not NemesIIS activity.

### `9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader, miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `agent-windows-stable`, the Rust-based third-stage dropper delivered from a Cloudflare R2 URL; it delivers an XMRig miner.

### `a50d9954c0a50e5804065a8165b18571048160200249766bfa2f75d03c8cb6d0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `svchost malware`. Huntress does not say whether this is the Rust Stratum relay at `C:\Windows\Temp\svchost.exe` or the `svchost.exe` on the NukeRAT delivery bucket (C-04), so it is left unclustered.

### `a976f0d51770b827dc18a34203d5553d09c95834183e8a614b648ce5f8963e01`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Field Effect (sample analysis, Variant E): `config_oegzvp.tmp` from `avkiller_2d.zip`, apparently an encrypted payload.

### `c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: ransom_note; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): SHA-256 of the `README.md` ransom note, which contains the qTox contact ID.; first seen 2026-12-12

### `f004643fe2538eae4051661e0a567498d46c81c934bf0e0a8ea2ed454e39cc41`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Field Effect (sample analysis): `nw.exe`, a 64-bit Rust program whose hash matches the TDGate remote access trojan sample published by Blackpoint Cyber; its configuration names TDGate C2 888317[.]xyz on port 443, td-pool-01[.]f1push-eino[.]workers[.]dev, a WebSocket tunnel path and the pool gulf[.]moneroocean[.]stream:443. Field Effect has not seen it run on monitored servers.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (vantage not stated): a file named `nw.exe`; the report says script `x` downloads `nw.exe` from hxxp://149.104.111[.]71/nw.exe.

### `f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `project.xml`, the MSBuild inline-task loader that decrypts and loads the encryptor in memory.; first seen 2026-12-12

## sha1

### `184c24db0ae29cc0411c4e69675a94f40c16c224`

type: sha1 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: loader; first-hand, confidence high; Rapid7 (sample analysis): hash of `Wmdrb`, the obfuscated PowerShell loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb, which runs a shellcode runner that injects the C-09 Cobalt Strike beacon.

### `93b2fbc10a13f1ae7f7d2a7fca187e70ccf5724d`

type: sha1 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-1 of the decrypted encryptor DLL `FileEncryptor20.dll`.; first seen 2026-12-12

## md5

### `2c112fa0eb1163d2e7cec6965aff9539`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress (sample analysis): MD5 of `payload.dat`, the ransomware bundle the SOC pulled from an incident.; first seen 2026-12-12

### `46c4c75c8187157b3ba1fdfa649a0ed0`

type: md5 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: loader; first-hand, confidence high; Rapid7 (sample analysis): hash of `Wmdrb`, the obfuscated PowerShell loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb, which runs a shellcode runner that injects the C-09 Cobalt Strike beacon.

### `616655b9a3f6735e58eaa828ef63c94f`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): MD5 of the decrypted encryptor DLL `FileEncryptor20.dll`.; first seen 2026-12-12

### `a58efa10bd5e0f7e755f1818079bb711`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (sample analysis): MD5 of `project.xml`, the MSBuild inline-task loader.; first seen 2026-12-12

## file_path

### `%Startup%\MicrosoftEdgeUpdate.cmd`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence high; Huntress (victim telemetry): Startup-folder persistence of the EtherHiding Python backdoor; `%Startup%` is Huntress's placeholder for the Startup folder.

### `%TEMP%\EdgeComponentStaging\`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, more than 100 hosts): folder from which encoded PowerShell, via IEX, launched an embedded Python 3.11.7 interpreter that ran a randomly named script through `pythonw`. The script is a backdoor that reads its C2 address from an Ethereum smart contract (EtherHiding).

### `%TEMP%\W<digits>\zoom.exe`

type: file_path · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): signed `zoom.exe` run hidden from a random folder under the temporary directory so it side-loads the unsigned `WINMM.dll` beside it. Vendor spelling "a W<random number> folder under the temporary directory".

### `%TEMP%\s.b64`

type: file_path · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry): Base64 copy of the web shell that `certutil -decode` decodes into the web root and that the command then deletes; Field Effect says a leftover file indicates a web shell write attempt.

### `%windir%\sysnative\werfault.exe`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): x64 `SpawnTo` process into which the C-09 beacon injects. A legitimate Windows binary. Rapid7's prose labels it `pawnto_x64`.

### `ASPNET_Cache`

type: file_path · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: staging_path; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13): folder the renamed XMRig miner `iisexpress_worker.exe` ran from. Unit 42 gives no full path and does not say who created the folder; the name could belong to a legitimate application cache (our note).; first seen 2026-12-13

### `App_Start`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `C:\ProgramData\DeviceHealth_4fa56c1087\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader, staging_path; first-hand, confidence high; Huntress SOC (victim telemetry, ransomware incident): MSBuild project that `MSBuild.exe` ran as SYSTEM from scheduled task `D4fa56c1087`; one observed instance of the `DeviceHealth_<10hex>` staging folder.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_9ed200e6d1`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): payload directory holding `payload.dat`, `project.xml` and `task.xml` (vendor spelling `C:\ProgramData\DeviceHealth_9ed200e6d1\{payload.dat,project.xml,task.xml}`). Per Huntress's sample analysis the loader deletes these files and the folder after use.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_<10hex>\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader, staging_path; first-hand, confidence high; Huntress (victim telemetry and sample analysis): MSBuild project run by the scheduled task, a `CodeTaskFactory` inline task that AES-256-decrypts a .NET DLL and loads it with `Assembly.Load`, so the DLL stays off disk. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\project.xml`.; first seen 2026-12-12; VARIANT: the IOC table says the contents of the on-disk `project.xml` were not recovered, while Update #8 analyses a copy unpacked from `payload.dat` (SHA-256 f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd), Huntress; likely reason: the loader deletes the on-disk file (anti-forensics); VARIANT: Lupovis, relaying r3nzsec, spells the same file `C:\ProgramData\DeviceHealth_<any>\project.xml` (vendor `DeviceHealth_*`); different precision, not a different artifact
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: loader, staging_path; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): MSBuild project file that loads the encryptor; Unit 42 says the staging files are deleted almost immediately. Vendor spelling `C:\ProgramData\DeviceHealth_<10 hex characters>\project.xml`.; first seen 2026-12-12; VARIANT: Lupovis, relaying r3nzsec, spells the same file `C:\ProgramData\DeviceHealth_<any>\project.xml` (vendor `DeviceHealth_*`); different precision, not a different artifact; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)

### `C:\ProgramData\DeviceHealth_<10hex>\task.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry): task definition imported with `schtasks.exe /Create /XML`; the 10 hex characters match the task name. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\task.xml`.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_<any>\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: loader, staging_path; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: project files of the two `MSBuild.exe` processes that started as SYSTEM as children of `w3wp.exe` and ran the encryptor. Vendor spelling `C:\ProgramData\DeviceHealth_*\project.xml` (`<any>` stands for `*`); Lupovis also advises hunting for MSBuild project files there.; first seen 2026-12-12; VARIANT: Huntress and Unit 42 spell the same file `C:\ProgramData\DeviceHealth_<10hex>\project.xml`; different precision, not a different artifact; their spelling is the more specific match; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `C:\ProgramData\DeviceHealth_marker_9ed200e6d1.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): marker file for the same folder ID. Per Huntress's analysis the loader writes the user, then `payload=<assembly full name>` and OK once the type resolves, which Huntress reads as an operator status check.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_marker_<10hex>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress (victim telemetry): marker file named in the staging record for a task. Vendor spellings `C:\ProgramData\DeviceHealth_marker_[10 hex characters].txt` (IOC table) and `C:\ProgramData\DeviceHealth_marker_<id>.txt` (Update #8 text).; first seen 2026-12-12

### `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp\WinComponent.lnk`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): all-users Startup shortcut to `winsvc.exe`; needs administrator rights.

### `C:\ProgramData\netsvc`

type: file_path · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, attacker commands in Update #3): folder a Monero-miner operator tried to exclude from Windows Defender, intended as its payload location.

### `C:\ProgramData\winsvc.exe`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload, persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E, one server): saved copy of `v8agent.exe`, run and then given six persistence methods; Field Effect also advises looking for `winsvc.exe` in temporary folders.

### `C:\Users\Public\AGHelper_x64.exe`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence medium; Field Effect (victim telemetry, one server, hands-on): executable the threat actor ran several times from the world-writable `C:\Users\Public` after interactive discovery commands (`tasklist /svc`, `ipconfig /all`, `arp -a`, `net view /domain`) run one at a time through `w3wp.exe`; Field Effect does not describe the tool.

### `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: staging_path; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): loader staging file; Unit 42 does not describe its contents.; first seen 2026-12-12; VARIANT: Huntress reports `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (a file directly in `C:\Windows\Temp`) on Windows Server 2012 R2 hosts; likely reason: different hosts and Windows versions (newer Windows builds give SYSTEM processes `C:\Windows\SystemTemp` as their temp folder, our reading) or a different loader build; match both

### `C:\Windows\TEMP\o_<6alnum>.txt`

type: file_path · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command-output file the loader writes and reads back through a web request; the same name appears in the IIS log read-back path. Vendor spelling `C:\Windows\TEMP\o_[a-z0-9]{6}.txt` (six lowercase letters or digits); the IOC CSV also carries a truncated `C:\Windows\TEMP\o_[6`.
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): output file of the machine-key collection command; it was retrieved (Rapid7 does not say by whom). Vendor spelling `o_<6 chars>`, character set not given; the sample is `C:\WINDOWS\TEMP\o_yvsho6.txt`.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry): output file of an arithmetic check (Variant F) and of hands-on discovery commands run one at a time on one server. Vendor spelling "C:\Windows\TEMP\o_ followed by six random characters and .txt"; Field Effect does not give the character set.

### `C:\Windows\Temp\H_<6hex>\<any>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: staging_path; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): loader staging files. Vendor spelling `C:\Windows\Temp\H_<6 hex characters>\*.txt` (`<any>` stands for the `*` wildcard). A short random folder pattern that other software could produce (our note).; first seen 2026-12-12

### `C:\Windows\Temp\KB<digits>.tmp`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence low; Huntress (victim telemetry): temporary file that `whoami` output is written to during code-execution checks. Vendor spelling `C:\Windows\Temp\KB<digits>.tmp`; the IOC CSV carries a truncated `C:\Windows\Temp\KB`. A KB-numbered temp file name can occur legitimately (our note).
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence low; Field Effect (victim telemetry, Variant F): output file of a `whoami` check. Vendor spellings `C:\Windows\Temp\KB<digits>.tmp` (IOC table) and `c:\windows\temp\KB<digits>.tmp` (text). A KB-numbered temp file name can occur legitimately (our note).

### `C:\Windows\Temp\gp.exe`

type: file_path

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): where `GodPotato-NET4.exe`, fetched with `certutil.exe`, was saved. The public GodPotato tool's saved path: a match means the tool, not NemesIIS.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: tool; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table; vantage not stated): GodPotato. Matches Huntress's report (our reading). The public tool's saved path: a match means the tool, not NemesIIS.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `C:\Windows\Temp\hdbnljaf<any>`

type: file_path · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: marker; first-hand, confidence high; Field Effect (victim telemetry): files the Filebin command lists eight seconds after starting the script, "which appears to be" a check that the script produced its output. Vendor spelling `hdbnljaf*` (files beginning `hdbnljaf`).

### `C:\Windows\Temp\nemesis_url-main_<PID>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, ransomware incidents on Windows Server 2012 R2): staging record written by code running in the IIS worker; it lists the work folder, the marker file, `admin=False` and the `schtasks.exe /Create` command, and the number is the IIS worker's PID. Vendor spelling `C:\Windows\Temp\nemesis_url-main_[PID].txt`.; first seen 2026-12-12; VARIANT: Unit 42 reports `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` (a `nemesis_url` folder under `C:\Windows\SystemTemp`) on an Exchange server; likely reason: different hosts and Windows versions (newer Windows builds give SYSTEM processes `C:\Windows\SystemTemp` as their temp folder, our reading) or a different loader build; match both

### `C:\Windows\Temp\p.ps1`

type: file_path · clusters: [C-07](clusters/C-07-nemesiis-end-toolset.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry): where the Filebin script was saved and run hidden with `-ep bypass`; on one server it compiled C# code in a temporary directory and listed saved Wi-Fi profiles with `netsh wlan show profiles`, which Field Effect calls consistent with credential discovery, not proof of theft.

### `C:\Windows\Temp\svc.exe`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry): intended download path of `cve.exe` (attempted, blocked).

### `C:\Windows\Temp\svchost.exe`

type: file_path · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): Rust-based local Stratum relay, run with `--bypass` alongside the XMRig binary `nm-helper.exe` and pointed at MoneroOcean; Huntress counts this as a second, separate mining operator.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): where the Rust-based Stratum relay was saved. `svchost.exe` in a temporary folder is also the name Field Effect's Base64-fragment upload decodes to.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `C:\Windows\WinSxS\<any>aspnet_webadmin<any>\default.aspx`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: target; first-hand, confidence low; Huntress (exploit analysis and lab validation): stock ASP.NET Web Administration page in the WinSxS component store that the published exploit uses as its carrier; `w3wp.exe` reading it is one of Huntress's strongest host signals (see detections). IOC CSV spelling `C:\Windows\WinSxS...\aspnet_webadmin...\default.aspx`; Huntress's regex places the `aspnet_webadmin` folder directly under WinSxS. A legitimate Windows file.

### `C:\inetpub\wwwroot\default_jsbg.ashx`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): C# generic handler a PowerShell command tried to write into the web root; whether it was created is not established. It answers only POST requests with an `X-Correlation-ID` header derived from the host name and a hard-coded secret, AES- and XOR-encrypts commands and output, runs commands through `cmd.exe /C`, and returns every response as a fake IIS 404 page with the output in an HTML comment.

### `C:\inetpub\wwwroot\w<8hex>.aspx`

type: file_path · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: webshell; first-hand, confidence medium; Field Effect (victim telemetry, attempted): single-line C# page that reads a Base64 command from request parameter `p`, runs it with `cmd.exe /c` (built from three fragments to avoid content matching) and writes the output; the name differs on every server. An endpoint policy blocking `certutil -decode` stopped the write, and file checks found no web shell. Vendor spelling `w<eight hex characters>.aspx`.

### `Config`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `aspnet_client`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `system_web`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

## file_name

### `<8hex>_svc.cmd`

type: file_name · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence medium; Huntress (victim telemetry): randomly named CMD file used as persistence by the EtherHiding Python backdoor; `<8hex>` stands for eight hex characters.

### `<any>.q7x`

type: file_name · ⚠ pattern, not a literal value

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: webshell; relayed, confidence medium; Field Effect relays SOCRadar (vantage not stated): password-protected web shells with a custom `.q7x` extension registered in `web.config` to be processed as ASP.NET pages, which may evade searches limited to `.aspx`.

### `<any>.rox`

type: file_name · ⚠ pattern, not a literal value

- [Field Effect (via BleepingComputer)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: marker; relayed, confidence medium; Field Effect relays BleepingComputer (vantage not stated): extension of files renamed by Mallox ransomware run through NemesIIS on 2026-12-09. Vendor spelling "files renamed with a .rox extension".; first seen 2026-12-09

### `<any>.sorry`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (victim telemetry): extension the ransomware gives encrypted files, including IIS logs (`log.sorry`); the IOC table lists it as both `.sorry` and `*.sorry` (`<any>` stands for the original file name). Temporary names `.tmpab` and `.tmpac` appear during encryption.; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: marker; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server): extension of encrypted files; each file is first written to a temporary `.tmpab` file (`.tmpac` for configuration files) and then renamed. Unit 42 lists it as `.sorry` and says the extension and the ransom note match the Sorry ransomware family, which emerged in 2026 (a family match, not an actor).; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: the first `.sorry` file appeared about 7 seconds after the first exploit request, and Windows logged 46,833 distinct `.sorry` file paths over the next 52 minutes. Vendor spelling `.sorry`.; first seen 2026-12-12; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `Chrome-2.exe`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: payload, miner; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12 to 2026-12-13): file in `certutil` download attempts of an XMRig miner bundled with a Go worm that spreads over SSH, PostgreSQL, Docker and ActiveMQ. No payload ran: the first attempts targeted a .NET Framework build that was not on the server and later ones hit another attacker's lock-out.

### `GodPotato-NET4.exe`

type: file_name

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): public GodPotato privilege-escalation tool fetched from GitHub with `certutil.exe` and saved as `C:\Windows\Temp\gp.exe`. Update #7 says Huntress Managed AV sees widespread GodPotato use. A match means the public tool, not NemesIIS.

### `HOSTNAME.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary that `w3wp.exe` started directly, with no `cmd.exe` in between, in the marker-and-direct-process exploit shape seen on one endpoint. Listed in the IOC CSV with no description; a legitimate Windows binary.

### `README.md`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: ransom_note; first-hand, confidence low; Huntress (sample analysis): ransom note the encryptor writes to directories. A common legitimate file name, so match it only together with other activity; the encryptor itself skips files named `README.md` and `info.txt`. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: ransom_note; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server): name of the ransom note, which contains a qTox contact ID (note SHA-256 c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe). A common legitimate file name; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: ransom_note; relayed, confidence low; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: ransom notes named `README.md` appeared during encryption. A common legitimate file name (Lupovis's hunt matches it only when `MSBuild.exe` writes it); part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `RECOVERY INFORMATION.txt`

type: file_name

- [Field Effect (via BleepingComputer)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: ransom_note; relayed, confidence medium; Field Effect relays BleepingComputer (vantage not stated): ransom note of Mallox ransomware run through NemesIIS on 2026-12-09. A Mallox family artifact: a match shows Mallox, not NemesIIS (our note).; first seen 2026-12-09

### `ROUTE.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary seen beneath the loader's `cmd.exe` during discovery (`route print`). Listed in the IOC CSV with no description; a legitimate Windows binary.

### `WINMM.dll`

type: file_name · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence low; Field Effect (payload retrieval, Variant E): unsigned DLL beside `zoom.exe` in the archive, sharing its name with a Windows system library so the signed program loads it from its own folder. A Windows library name, so generic.

### `_vti_<6hex>.aspx`

type: file_name · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress (victim telemetry, some investigations): small keyed webshells dropped after the attacker checked which IIS folders it could write to, in the subfolders `aspnet_client`, `system_web`, `Config` and `App_Start`. They survive patching and IIS restarts.

### `avkiller_2d.zip`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant E): archive of `zoom.exe` (signed), `WINMM.dll` (unsigned, side-loaded) and `config_oegzvp.tmp` (apparently an encrypted payload); a tool that "appears designed" to disable security software.

### `config_oegzvp.tmp`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Field Effect (payload retrieval, Variant E): third file in `avkiller_2d.zip`; not an executable and "appears to be" an encrypted payload.

### `defauIt.aspx`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: marker; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12): name, with a capital I in place of the lowercase l, that the "nms" attack gave the WinSxS `default.aspx` pages the exploit depends on, using a self-deleting scheduled task that took ownership of those WinSxS folders. It locked other attackers out: every later exploit attempt returned HTTP 404 while the server stayed unpatched and compromised.; first seen 2026-12-12

### `finalnimagent.exe`

type: file_name

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): file `certutil.exe` downloaded and saved as `iis2.exe`.

### `gp.exe`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names `C:\Windows\Temp\gp.exe` as the saved GodPotato binary. A short generic name.

### `iis2.exe`

type: file_name

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: payload; relayed, confidence medium; Field Effect relays other vendors (Update 3, without naming them; the IOC table credits Sophos; vantage not stated): name a file fetched with `certutil.exe` was saved as.

### `iisexpress_worker.exe`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: miner; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13; recovered from a memory dump): XMRig 6.27.0 with its strings renamed to IIS-like names, run from `ASPNET_Cache` by an attacker using what Unit 42 calls "YK" tooling; it connected over TLS to private relays (ports such as 80, 443 and 3000), not public pools.; first seen 2026-12-13

### `install.ps1`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence low; Huntress (victim telemetry): PowerShell loader retrieved from 45.39.198[.]18. A common file name on its own.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; relayed, confidence low; Field Effect relays unnamed researchers (Update 4; vantage not stated) in wording that matches Huntress's report (our reading): a PowerShell loader. A common file name on its own.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `m15.dll`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence low; Huntress (victim telemetry and string analysis; 29 RD Gateway / RD Web Access hosts between 17:16 and 19:15 UTC, date not stated, reported in Update #3): about 8 KB .NET DLL delivered as small base64 chunks over many sessions and reassembled on the host. Per Huntress's reading of its strings it injects into IIS request handling in memory and steals the ASP.NET `machineKey`, including auto-generated keys. A short generic name, so left untagged; this is the C-03 activity.

### `netsvc.exe`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence low; Huntress (victim telemetry, attacker commands in Update #3): Monero-miner executable associated with `C:\ProgramData\netsvc`; attacker commands restarted it if it stopped. A service-like name that other software could use (our note), so generic.

### `nm-helper.exe`

type: file_name · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: miner; first-hand, confidence medium; Huntress (victim telemetry): XMRig-based miner binary used with the local Stratum relay and pointed at MoneroOcean. Not a known Windows or common software file name (our note).; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: miner; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): XMRig miner run alongside the Stratum relay.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `nmx_<8hex>.txt`

type: file_name · ⚠ pattern, not a literal value

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): command-output file name; Field Effect's hunting guidance lists `nmx_*.txt` beside `C:\Windows\TEMP\o_*.txt`. Vendor spelling "nmx_ followed by eight hexadecimal characters and .txt".

### `nw.exe`

type: file_name · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence low; Field Effect (sample analysis, Variant D): name of the TDGate executable `x` downloads (part of the C-05 activity). Also the executable name of the NW.js runtime (our note), so left untagged because it is generic.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; relayed, confidence low; Field Effect credits Blackpoint Cyber with reporting `nw.exe` as the TDGate remote access trojan (IOC table; vantage not stated). Part of the C-05 activity, left untagged because the name is generic.

### `preStartInitList.web`

type: file_name · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: persistence; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13): file in `Temporary ASP.NET Files` that listed the "YK" miner's persistence DLL (a component Unit 42 names PHOENIX), so the DLL loaded on every application pool start with no service, scheduled task or Run key; the DLL answered NemesIIS-pattern requests lacking the attacker's secret header with an empty HTTP 200. A legitimate ASP.NET file name (our note): look for unexpected DLLs it lists, not for the file.; first seen 2026-12-13

### `sh.aspx`

type: file_name · ⚠ Do not block

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: webshell; relayed, confidence low; Field Effect relays Microsoft (vantage not stated): a web shell name in Microsoft's reported post-exploitation activity. A short generic name.

### `svchost.exe_0.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): first of three Base64 fragment files written to the temporary directory by repeated `echo|set /p=` commands from `w3wp.exe`, which need no outbound download; encoded PowerShell waits up to a minute for all three, joins and decodes them into `svchost.exe` in the temporary directory and runs it. Field Effect has not confirmed whether that file is the TDGate tool Variant D saves under the same name.

### `svchost.exe_1.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): second of three Base64 fragment files joined into `svchost.exe` in the temporary directory (see `svchost.exe_0.b64`).

### `svchost.exe_2.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): third of three Base64 fragment files joined into `svchost.exe` in the temporary directory (see `svchost.exe_0.b64`).

### `v8agent.exe`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): name of the payload on the download host, saved as `C:\ProgramData\winsvc.exe`; Field Effect does not describe it.

### `zoom.exe`

type: file_name · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence low; Field Effect (payload retrieval, Variant E): legitimate Zoom executable from `avkiller_2d.zip` used to side-load `WINMM.dll`. Legitimate signed software, so generic.

### `zz_probe.txt`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Field Effect (victim telemetry, Variant C; first seen on a physical server running an end-of-life OS): file an encoded PowerShell probe writes and immediately deletes in every directory down to two levels under the web root, reporting each as writable (`W|`) or not (`D|`) so the operator knows where a web shell could go. Seen with roots `C:\inetpub\wwwroot` and `C:\Program Files\Windows Server\Bin\WebApps\Site` (Windows Server Essentials). Field Effect says the name resembles artifacts of recent AI-driven web application intrusions, with no connection established.

## scheduled_task

### `D4fa56c1087`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): one-shot scheduled task that ran `MSBuild.exe` as SYSTEM on `C:\ProgramData\DeviceHealth_4fa56c1087\project.xml`. Huntress gives the name without its folder; the payload analysis places these tasks in `\Microsoft\Windows\DeviceHealth\`.; first seen 2026-12-12

### `MicrosoftEdgeUpdateTask<4hex>`

type: scheduled_task · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence medium; Huntress (victim telemetry; Update #4 text, not in the IOC table): scheduled-task persistence of the EtherHiding Python backdoor. Legitimate Microsoft Edge update tasks share the `MicrosoftEdgeUpdateTask` prefix (our note), so match the four-hex suffix exactly.

### `WinComponent`

type: scheduled_task

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` at logon (`schtasks /create /tn WinComponent ... /sc onlogon`).

### `WinUpdate`

type: scheduled_task · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence low; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` at startup as SYSTEM with highest privileges; needs administrator rights. A generic name that legitimate software could use (our note).

### `WinWatchdog`

type: scheduled_task

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` every five minutes; Field Effect says it can be created and run under the application pool identity without privilege escalation.

### `\Microsoft\Windows\DeviceHealth\D9ed200e6d1`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): scheduled task named after the staging folder `DeviceHealth_9ed200e6d1`, one instance of the `D<10hex>` task pattern; Huntress does not say which incident or sample it came from. Per Huntress's analysis these tasks are one-shot launchers, not persistence.; first seen 2026-12-12

### `\Microsoft\Windows\DeviceHealth\D<10hex>`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry, multiple incidents): task created with `schtasks.exe /Create /XML` and deleted shortly afterward; it masquerades as a Microsoft Device Health task (author Microsoft, hidden, fires on registration, principal S-1-5-18). Vendor spelling `\Microsoft\Windows\DeviceHealth\D[10 hex characters]`, regex `\Microsoft\Windows\DeviceHealth\D[0-9a-f]{10}`.; first seen 2026-12-12; VARIANT: Unit 42 spells the same task `\Microsoft\Windows\DeviceHealth\D<any>` (vendor `D<ID>`, no length given); different precision, not a different artifact; match ours

### `\Microsoft\Windows\DeviceHealth\D<any>`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: loader; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): scheduled task deleted by the encryptor before encryption. Vendor spelling `\Microsoft\Windows\DeviceHealth\D<ID>` gives no length, so it is written with `<any>`.; first seen 2026-12-12; VARIANT: Huntress spells the same task `\Microsoft\Windows\DeviceHealth\D<10hex>` (regex `D[0-9a-f]{10}`); different precision, not a different artifact; Huntress's spelling is the more specific match

### `npp_<digits>`

type: scheduled_task · ⚠ pattern, not a literal value

- [Field Effect (via Lupovis)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: persistence; relayed, confidence medium; Field Effect relays Lupovis (a Lupovis report on a NemesIIS operator, not processed here; vantage not stated): SYSTEM-level scheduled tasks of a backdoor DLL-side-loaded into a signed portable Notepad++ and launched through WMI, so it is not a child of `w3wp.exe`. Vendor spelling `npp_<number>`.

## registry_key

### `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\WinComponent`

type: registry_key

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): Run value pointing at `C:\ProgramData\winsvc.exe`. Vendor spelling "WinComponent value under HKCU\Software\Microsoft\Windows\CurrentVersion\Run".

### `HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys`

type: registry_key · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: target; first-hand, confidence low; Field Effect (victim telemetry; described in Update 3, observed first-hand by Update 6): legitimate key where ASP.NET stores automatically generated machine keys; the machine-key theft command queries it with `reg query ... /s` from the IIS worker. Legitimate on its own.
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: target; first-hand, confidence low; Rapid7 (telemetry from impacted customers): legitimate key where ASP.NET stores auto-generated machine keys; the machine-key collection command queries it with `reg query ... /s`, and Rapid7 says the output held the full `AutoGenKeyV4` key. Legitimate on its own.

### `HKLM\Software\Microsoft\Windows\CurrentVersion\Run\WinComponent`

type: registry_key

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): Run value pointing at `C:\ProgramData\winsvc.exe`; needs administrator rights. Vendor spelling "WinComponent value under HKLM\Software\Microsoft\Windows\CurrentVersion\Run".

## mutex

### `Global\WinSingle`

type: mutex · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (sample analysis): single-instance mutex of the encryptor `FileEncryptor20.dll`.; first seen 2026-12-12

## http_header

### `Cookie: 8VN_9UCLRGUJLNXY5V9DBPGQ9GRK18AKHEBY=<any>`

type: http_header · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium) · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): cookie that carries the beacon metadata in the GET requests of the C-09 beacon. Vendor spelling `<XOR + NetBIOS uppercase Metadata>`.

### `X-ATOUXL`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): request header that carries the payload URL to the injected code in the 2026-12-12 Sorry attack. Unit 42 says the header name changes every run (also `X-BEEWOS`, `X-XPRKPD`, `X-JBWHIR`) and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.; first seen 2026-12-12; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: the random header that carried the payload URL hxxp://198.211.104[.]54/data.js in the 57 requests from 168.144.137[.]247 at 04:30 UTC on 2026-12-12, as shown in r3nzsec's diagram. Unit 42 and Lupovis say the name changes every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `X-Aedoyf`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 168.144.137[.]247 against a SharePoint sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-13T08:25Z

### `X-BEEWOS`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, network capture of Sorry runs, 2026-12-12 to 2026-12-13): one of the per-run names of the header that carries the payload URL to the injected code, with `X-ATOUXL`. Unit 42 says the name changes every run and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.

### `X-Bjgzpx`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 168.144.137[.]247 against an Ivanti service management sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-13T10:49Z

### `X-Cache`

type: http_header · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence low; Field Effect (analysis of the handler): response header with value `MISS`, `BYPASS` or `HIT` that `default_jsbg.ashx` adds to its fake IIS 404 page for requests that fail its checks. Common on CDNs and caches (our note), so generic.

### `X-Cjpqda`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T22:00Z

### `X-Correlation-ID`

type: http_header · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence low; Field Effect (analysis of the handler): request header `default_jsbg.ashx` requires on POST requests, whose value is derived from the host name and a hard-coded secret. A common legitimate tracing header (our note), so generic.

### `X-Dgyfrw`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against a SharePoint sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T22:04Z

### `X-Eixfyy`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 64.225.113[.]131 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T10:09Z

### `X-Ejqtgq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-11T22:18Z

### `X-Eqteck`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 143.198.171[.]155 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T06:25Z

### `X-Fakkpz`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 168.144.137[.]247 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-13T08:31Z

### `X-Iftlma`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 64.225.113[.]131 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T11:43Z

### `X-Ilhlbc`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 143.198.171[.]155 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T09:27Z

### `X-JBWHIR`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, network capture of Sorry runs, 2026-12-12 to 2026-12-13): one of the per-run names of the header that carries the payload URL to the injected code, with `X-ATOUXL`. Unit 42 says the name changes every run and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.

### `X-Marker`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: marker; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry): response header with a random value that the in-process probe from 23.166.88[.]6 adds so the sender can confirm exploitation; visible only where reverse-proxy or WAF logs record response headers.; first seen 2026-12-09T08:56Z

### `X-Mzlvcq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T19:59Z

### `X-Uvkuwv`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T04:51Z

### `X-XPRKPD`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, network capture of Sorry runs, 2026-12-12 to 2026-12-13): one of the per-run names of the header that carries the payload URL to the injected code, with `X-ATOUXL`. Unit 42 says the name changes every run and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.

### `X-Yrlnbq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an Ivanti service management sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T20:16Z

## user_agent

### `Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:137.0) Gecko/20100101 Firefox/137.0`

type: user_agent · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence low; Field Effect (IIS logs of one exploited server): browser user agent sent by both exploit sources, 23.166.88[.]6 and 38.114.120[.]119, about 50 minutes apart with different payloads; Field Effect says legitimate browsers also use it, so correlate with exploit request patterns, and reads the pair as consistent with shared exploit tooling rather than one operator.; first seen 2026-12-09T08:56Z; last seen 2026-12-09T09:47Z

### `Mozilla/5.0 (Windows; U; Windows NT 5.1; fr; rv:1.9.2) Gecko/20100115 Firefox/3.6`

type: user_agent · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence low; Rapid7 (beacon configuration and analysis): user agent the Cobalt Strike beacon of C-09 sends with its GET and POST requests to 38.33.137[.]165. An old Firefox 3.6 browser string, legitimate on its own (our note).

### `NemesIIS-Key-Go/1.0`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `NemesIIS-Killworld-Go/1.0`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `NemesIIS-PoC`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `Nemesiis-cve-2026-142748-weaponized`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `nemesiis-cve-2026-142748-c/1.0`

type: user_agent

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; first-hand, confidence medium; Lupovis sensor network: user agent of the `GET /` checks that 154.201.91[.]13 sent to Confluence, Danfoss and F5 sensors on 11, 12 and 13 December; Lupovis calls the sender a NemesIIS checker. A self-named checker that may be a shared or public tool (our note).; first seen 2026-12-11; last seen 2026-12-13
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: user agent of the requests from 154.201.91[.]13 that exploited the server at 07:02 UTC on 2026-12-11 and installed a GX bot implant.; first seen 2026-12-11T07:02Z

## tox_id

### `7584478F2ACF7AA64AFFAA5A6D486B83706F1602B2C2617A60287B1FB12E9A284B369A2AD0F4`

type: tox_id · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: contact; first-hand, confidence high; Huntress (sample analysis): qTox ID in the `README.md` ransom note, which tells victims to contact the operator through qTox, offers a test decryption and suggests a data recovery company if the operator cannot be reached.; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: contact; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): attacker contact in the `README.md` ransom note. The same ID Huntress recovered from its own sample in a different intrusion (see C-01).; first seen 2026-12-12

## crypto_key

### `IVgBsOqxV2cWI6VsH2DIFCaJPqvgqbuNDjx/5xCp00Y=`

type: crypto_key · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: crypto_material; first-hand, confidence high; Huntress (sample analysis): base64 AES-256 key hardcoded in `project.xml` that decrypts the encryptor DLL.; first seen 2026-12-12

## dotnet_module

### `FileEncryptor20`

type: dotnet_module · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: encryptor; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): in-memory encryptor loaded by the MSBuild inline task; no ransomware executable is written to disk.; first seen 2026-12-12; last seen 2026-12-13; VARIANT: Huntress names the same encryptor `FileEncryptor20.dll`; different precision; match both; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: encryptor; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: r3nzsec's Defender saw `FileEncryptor20` in both `MSBuild.exe` processes; Lupovis says it is loaded in memory.; first seen 2026-12-12; VARIANT: Huntress names the same encryptor `FileEncryptor20.dll`; different precision; match both; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `FileEncryptor20.dll`

type: dotnet_module · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence medium; Huntress (sample analysis): .NET encryptor assembly built against the CLR 2.0 runtime string and loaded in memory by the MSBuild loader. Huntress says its leftovers (`TestMode`, a `C:\test\` root) point to an immature or hand-built tool.; first seen 2026-12-12; VARIANT: Unit 42 names the same encryptor module `FileEncryptor20` (no `.dll`); different precision; match both

### `single_any`

type: dotnet_module · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: loader; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): .NET module of the in-memory loader that the injected code downloads and runs with `Assembly.Load`; the loader starts `MSBuild.exe` with a project file whose inline C# task loads the encryptor.; first seen 2026-12-12

## command_line

### `"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\MSBuild.exe" /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_<10hex>\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry): 64-bit MSBuild launched as SYSTEM by the scheduled task, quiet and with no node reuse, followed by `csc.exe` (command file in a random folder under `C:\Windows\TEMP`) and `cvtres.exe`. Vendor spelling uses `[10 hex characters]`.; first seen 2026-12-12

### `"C:\Windows\System32\cmd.exe" /c <any> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command line of the two-request run-and-read-back loader started by `w3wp.exe`; a POST runs the command and a GET reads the output file back. Vendor spelling uses `[command]` and `o_[6 characters].txt`; Huntress's file-name regex is `o_[a-z0-9]{6}`.; VARIANT: Field Effect reports one instance, `cmd.exe /c set /a <digits>+<digits> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1` (same output-file pattern, a specific command)

### `"cmd.exe" /c findstr /si /i /m "connectionString AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY machineKey EncryptionKey DecryptionKey DATABASE_URL" C:\inetpub\wwwroot\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords in the web root, the IIS configuration directory and `C:\ProgramData`.; VARIANT: Huntress's row spells the same command with an unquoted `cmd.exe`

### `"cmd.exe" /c findstr /si /i /m "password passwd pwd secret api_key apikey token" C:\inetpub\wwwroot\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, which also requested cloud instance-metadata credentials with `curl.exe` (including an IMDSv2 token) whatever the hosting, listed scheduled tasks, queried the Winlogon registry key and dumped environment variables with encoded PowerShell.

### `"cmd.exe" /c findstr /si /i /m "password secret api" C:\ProgramData\*.config C:\ProgramData\*.json`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, here configuration and JSON files in `C:\ProgramData`.

### `"cmd.exe" /c findstr /si /i /m "password userName machineKey connectionString" C:\Windows\System32\inetsrv\config\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, here the IIS configuration directory.

### `%TEMP%\svchost.exe --bypass`

type: command_line · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Field Effect (analysis of the retrieved script `x`, Variant D): `x` saves `nw.exe` as `svchost.exe` in the temporary directory and, if it is larger than 300,000 bytes, runs it in a hidden window with `--bypass`; the file also accepts `--nosb`. Field Effect says the file name, argument and pool match the Rust Stratum relay other researchers reported, so the two reports describe the same tool.; VARIANT: Huntress, and Field Effect relaying researchers, spell it `C:\Windows\Temp\svchost.exe --bypass` (the temporary directory of a service identity, our reading)

### `%windir%\syswow64\svchost.exe -k wksvc`

type: command_line · ⚠ Do not block · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): x86 `SpawnTo` process into which the C-09 beacon injects. A legitimate Windows binary and service-host argument. Rapid7's prose spells it with doubled backslashes.

### `C:\Windows\System32\cmd.exe /c (echo NEMESIIStzfn900&findstr /s /i /c:machineKey C:\WINDOWS\Microsoft.NET\Framework64\v4.0.30319\Config\*.config&echo NEMESIIStzfn901&findstr /s /i /c:machineKey C:\WINDOWS\Microsoft.NET\Framework\v4.0.30319\Config\*.config&echo NEMESIIStzfn902&whoami /user&echo NEMESIIStzfn903&reg query HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys /s) > C:\WINDOWS\TEMP\o_yvsho6.txt 2>&1`

type: command_line

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence high; Rapid7 (telemetry from impacted customers): sample command line sent after the enumeration commands to collect ASP.NET machine keys: `findstr` for `machineKey` in the 64-bit and 32-bit .NET Framework `Config` folders, `whoami /user` and `reg query` of `AutoGenKeys`, between `NEMESIIStzfn900` to `NEMESIIStzfn903` markers. The output file was retrieved (Rapid7 does not say by whom) and held, per Rapid7, the account SID and the full `AutoGenKeyV4` machine key, which could be used for further exploitation or persistence; Rapid7 says the actors target machine keys to keep access after a patch.; VARIANT: Field Effect gives the same command as a pattern, `cmd.exe /c (echo NEMESIIS<any>00&findstr ...) > C:\Windows\TEMP\o_<any>.txt`, with quoted arguments and no `2>&1` (same command, other runs or tool versions)

### `C:\Windows\Temp\svchost.exe --bypass`

type: command_line · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): command that runs the Rust-based local Stratum relay.; VARIANT: Field Effect's sample analysis gives `%TEMP%\svchost.exe --bypass` (the loader saves to the temporary directory of the running identity); SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: loader; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): Rust-based Stratum relay run from `C:\Windows\Temp\svchost.exe` alongside `nm-helper.exe` and mining to MoneroOcean. Field Effect says it found the same command in the Variant D payload.; VARIANT: Field Effect's own sample analysis gives `%TEMP%\svchost.exe --bypass`; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `MSBuild.exe /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_4fa56c1087\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): observed command line of MSBuild run as SYSTEM by task `D4fa56c1087`, with that task's `project.xml` as its only argument; followed by `csc.exe`, `cvtres.exe` and `schtasks.exe /Delete` for the same task.; first seen 2026-12-12

### `cmd /c echo NEMESIIS-RCE:88s49DGP-%USERNAME%&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): command exploit source 38.114.120[.]119 sent at 2026-12-09T09:47Z to several WinSxS folder paths; the request for the installed .NET build returned HTTP 200 and ran it through the `WScript.Shell` object, which starts `cmd.exe` from `w3wp.exe`. Field Effect says the payload split its marker so the full string appears only in the command output, not in the request.; first seen 2026-12-09T09:47Z

### `cmd /c echo NEMESIIS-RCE:<any>-%USERNAME%&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): check whose marker names the vulnerability and carries an identifier and `%USERNAME%`, which resolves to the computer account name ending in `$`, so each response can be matched to its target. Vendor spelling `<identifier>`.; VARIANT: Rapid7 spells it `cmd /c echo NEMESIIS-RCE:<any>-<any>$&whoami`, with the host name and `$` where `%USERNAME%` stands (likely the same check after expansion, our reading)

### `cmd /c echo NEMESIIS-RCE:<any>-<any>$&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): the second enumeration command seen at all impacted customers to confirm exploitation: a marker naming the vulnerability, a token, and the host name followed by `$` (the computer account). Vendor spelling `<token>-<HOST>$`.; VARIANT: Field Effect spells the check `cmd /c echo NEMESIIS-RCE:<any>-%USERNAME%&whoami`, whose variable resolves to the computer account name ending in `$` (likely the same check before and after expansion, our reading)

### `cmd /c echo NMT<digits>-<digits>-<digit> & whoami & hostname & ver`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): check with a numeric `NMT` marker followed by three discovery commands. Field Effect says the marker formats suggest several tools or operators working from the same exploit.

### `cmd /c whoami&echo RCE:&set /a <digits>-1`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant A; near-identical tests at more than a dozen unrelated organisations on 2026-12-09): code-execution check started by `w3wp.exe` that prints a fixed label and subtracts 1 from a random eight-digit number that differs on every host, giving a scanner a value to match. Vendor spelling `<random number>`.; first seen 2026-12-09; VARIANT: Huntress lists the fragment `echo RCE:&set /a` (same check, less precise)
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): one of two enumeration commands Rapid7 says it saw at all impacted customers, run to confirm exploitation. Vendor spelling `<8 digits>`.; VARIANT: Huntress lists the fragment `echo RCE:&set /a` (same check, less precise)

### `cmd.exe /c (echo NEMESIIS<any>00&findstr /s /i /c:"machineKey" "C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\*.config"&echo NEMESIIS<any>01&findstr /s /i /c:"machineKey" "C:\Windows\Microsoft.NET\Framework\v4.0.30319\Config\*.config"&echo NEMESIIS<any>02&whoami /user&echo NEMESIIS<any>03&reg query "HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys" /s) > C:\Windows\TEMP\o_<any>.txt`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence high; Field Effect (victim telemetry): single machine-key theft command that searches both .NET Framework `Config` folders for `machineKey` elements, gets the account SID and queries the auto-generated key location, with a numbered marker before each step so a script can split the output. Vendor spelling `NEMESIIS<id>` and `o_<random>.txt`.; VARIANT: Rapid7 gives one literal run, `C:\Windows\System32\cmd.exe /c (echo NEMESIIStzfn900&...) > C:\WINDOWS\TEMP\o_yvsho6.txt 2>&1`, with unquoted arguments and `2>&1` (same command, another run)

### `cmd.exe /c del %TEMP%\o 2>nul & del %TEMP%\e 2>nul & findstr /i "physicalPath" %windir%\system32\inetsrv\config\applicationHost.config >> %TEMP%\o 2>> %TEMP%\e & echo ENDNMSS >> %TEMP%\o`

type: command_line · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence high; Field Effect (victim telemetry): second of three steps of the web shell deployment attempts, each run through `w3wp.exe`; reads the web root's location from the IIS configuration into the `ENDNMSS` output format.

### `cmd.exe /c del %TEMP%\o 2>nul & del %TEMP%\e 2>nul & whoami >> %TEMP%\o 2>> %TEMP%\e & echo ENDNMSS >> %TEMP%\o`

type: command_line · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence high; Field Effect (victim telemetry, Variant F): check that clears the output files `%TEMP%\o` and `%TEMP%\e`, appends `whoami` output and ends with the fixed string `ENDNMSS`; Field Effect says the same files and marker open the web shell deployment attempts, which ties those attempts to this format.

### `cmd.exe /c echo HG<8hex> && whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant B, 2026-12-09): code-execution check with a random marker of `HG` and eight hex characters; Field Effect says it may be a different tool, build or operator from Variant A. Vendor spelling `HG<eight hex characters>`.; first seen 2026-12-09

### `cmd.exe /c findstr /si /i /m "connectionString AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY machineKey EncryptionKey DecryptionKey DATABASE_URL" C:\inetpub\wwwroot\*`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry, one incident in Update #1): search of the web root for cloud credentials, application secrets, machine keys and connection strings. Update #1 writes it with a quoted `"cmd.exe"`.; VARIANT: Field Effect spells the same command with a quoted `"cmd.exe"`, as Huntress's Update #1 does

### `cmd.exe /c set /a <digits>+<digits> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): arithmetic check written to an output file in `C:\Windows\TEMP`. Vendor spelling `<number>+<number>` and `o_<six random characters>.txt`.; VARIANT: Huntress's run-and-read-back loader `"C:\Windows\System32\cmd.exe" /c <any> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1` (same output-file pattern, any command)

### `cmd.exe /c whoami > c:\windows\temp\KB<digits>.tmp`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): `whoami` written to a KB-numbered file in the Windows temporary directory.; VARIANT: Huntress spells it `whoami > C:\Windows\Temp\KB<digits>.tmp` (same check, without the `cmd.exe` prefix)

### `echo M<digits> & whoami & hostname & ver`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence medium; Field Effect (IOC table, Variant F; victim telemetry): the same check with a marker of `M` and seven digits. Vendor spelling "echo M followed by seven digits".

### `echo RCE:&set /a`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry): command fragment used to confirm remote code execution; Huntress also describes `set /a` arithmetic canaries (see detections).; VARIANT: Field Effect and Rapid7 give the full check `cmd /c whoami&echo RCE:&set /a <digits>-1` (same check, more precise)

### `findstr /s /i /c:machineKey C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\*.config`

type: command_line

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): the `findstr` step of the machine-key collection command, listed on its own as a hunting value. The sample command spells the folder `C:\WINDOWS\...` and runs the same search on the 32-bit `Framework` folder.

### `net stop MSSQLSERVER`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry and sample analysis): SQL Server service stop run as SYSTEM by the encryptor so database files unlock; the payload analysis spells it `net.exe stop MSSQLSERVER`. A common administrative command on its own; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence low; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: run before encryption to stop SQL Server; MySQL is stopped through `wmic` (command not given). A common administrative command; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `powershell -nop -c (pwd).Path`

type: command_line · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence low; Field Effect (victim telemetry, Variant F): PowerShell started by `w3wp.exe` that returns the working directory. Legitimate on its own.

### `powershell.exe -NoProfile -NonInteractive -Command [IO.File]::WriteAllBytes('C:\inetpub\wwwroot\default_jsbg.ashx',[Convert]::FromBase64String('<any>'))`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): web shell write with the whole file Base64-encoded in the command line; it does not use `certutil.exe`, so a policy that blocks `certutil -decode` does not stop it. Vendor spelling `<base64>`.

### `reg query HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys /s`

type: command_line

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): the registry step of the machine-key collection command, listed on its own as a hunting value; it reads the auto-generated machine keys.

### `schtasks.exe /Delete /TN \Microsoft\Windows\DeviceHealth\D<10hex> /F`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence high; Huntress (victim telemetry): anti-forensic removal of the scheduled task shortly after it ran. Vendor spelling uses `D[10 hex characters]`.; first seen 2026-12-12

### `whoami`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): enumeration command run after exploitation, often as `whoami.exe` directly under `w3wp.exe`. Legitimate on its own.

### `whoami > C:\Windows\Temp\KB<digits>.tmp`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry): code-execution check that writes `whoami` output to a KB-named temp file. Vendor spelling `whoami > C:\Windows\Temp\KB<digits>.tmp`.; VARIANT: Field Effect spells it `cmd.exe /c whoami > c:\windows\temp\KB<digits>.tmp` (same check, with the `cmd.exe` prefix)

### `wmic.exe service where "name like 'mssql%'" call stopservice`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (sample analysis): stops SQL Server services before encryption; Huntress says the encryptor runs the same command for `mysql%`. Legitimate on its own; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

## other

### `/Q1fc8a9OCb7AsC6f/poolGate`

type: other · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence high; Field Effect (sample analysis): second URL path embedded in `nw.exe` beside the WebSocket tunnel path (the name suggests a mining-pool gateway, our reading); type other because it is a URL path and Field Effect does not say which host serves it.

### `/Q1fc8a9OCb7AsC6f/wsTunnel`

type: other · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence high; Field Effect (sample analysis): WebSocket tunnel URL path embedded in `nw.exe`; type other because it is a URL path and Field Effect does not say which host serves it.

### `/Swagger/Define/ver2/v4.01/cloud/XLNZ7`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `POST URI` of the Cobalt Strike beacon to 38.33.137[.]165; type other because it is a URL path.

### `/Swagger/Display/ver2/v9.26/cloud/2A8GE`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `GET URI` of the Cobalt Strike beacon to 38.33.137[.]165; type other because it is a URL path.

### `987654321`

type: other · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): Cobalt Strike `License ID` (watermark) of the C-09 beacon. A watermark is shared by every beacon built from one license, so it is not specific to this activity (our note).

### `MoneroOcean`

type: other · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence low; Huntress (victim telemetry): public Monero mining pool that the `nm-helper.exe` miner pointed at; type other because it is a pool name. A public service, not attacker infrastructure; part of the C-05 activity, left untagged because it is generic.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-11; roles: mining_pool; relayed, confidence low; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): public Monero mining pool of the Stratum relay; Field Effect also found the pool in the Variant D payload. Type other because it is a pool name. A public service; part of the C-05 activity, left untagged because it is generic.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `WindowsUpgrade.Upgrade`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence medium; Huntress (sample analysis): .NET namespace and class (`WindowsUpgrade`, `Upgrade`) of the encryptor assembly; type other because it is a class name, not a module.; first seen 2026-12-12

### `ZT8kA2N8lF0rydJsXURN`

type: other

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-11; roles: crypto_material; first-hand, confidence high; Field Effect (analysis of the handler): hard-coded secret in `default_jsbg.ashx` from which, with the request's host name, the expected `X-Correlation-ID` value is derived; type other because it is a secret string.

### `_SAGVRQVD=<any>`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium) · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `POST Parameter` that carries the session ID in the POST requests of the C-09 beacon. Vendor spelling `<XOR + Base64URL SessionId>`.

### `nmsadm`

type: other · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: persistence; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12): hidden local administrator account created by an automated attack using what Unit 42 calls "nms" tooling, which also enabled RDP and a WinRM listener; type other because it is a local account name. Unit 42 says the account was never used because RDP and WinRM were not reachable from the internet. A short name that legitimate administration software could also use (our note), so generic: match it only with other activity.; first seen 2026-12-12

### `zyoIIB4x7Ucv3a3yfYkWSg==`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: crypto_material; first-hand, confidence high; Huntress (sample analysis): base64 AES initialization vector hardcoded in `project.xml` with the loader key; type other because it is an IV, not a key.; first seen 2026-12-12
