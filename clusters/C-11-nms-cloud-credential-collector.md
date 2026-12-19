# C-11: nms cloud-credential and machine-key collector (coral-86 relays)

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the reconnaissance and credential collection Acronis tracks as "nms" on servers worldwide on 2026-12-10 is probably (likely, 55–80%) one operation. Its tools are named after the vulnerability: a collector, `nemesis_collect.ps1` (token `nms-6f2a91c4`, an `NEM_C2` environment variable), loot files `%TEMP%\nemesis_part_<digits>.txt` and recon output in `C:\Windows\Temp\nms<digits>.txt`, followed by a hunt for ASP.NET machine keys. The collector posts compressed secrets to relays on Cloudflare Workers and a free eu[.]org subdomain (nemesis-relay[.]infraestrutura-dab[.]workers[.]dev, relay[.]coral-86[.]eu[.]org, nemesis-relay[.]coral-86-2[.]workers[.]dev); Sophos's IOC CSV lists `nc.ps1`, a cloud and Windows credential harvester, on the same three hosts.

The medium grade covers Acronis's nms recon and collection and Sophos's `nc.ps1` listings on the relay hosts. Acronis grades its own clustering medium, and we do not raise it: Acronis ties the servers by its tool and relays but publishes no server count or hash of the collector. Sophos's listings share the relay hosts (infrastructure) but give no date or activity. One operator is not shown.

- **Evidence base:** 1 independent observation: Acronis's endpoint telemetry (servers worldwide on 2026-12-10, credentials collected from some; count not given). Sophos's IOC listings of `nc.ps1` on the three hosts ("From Sophos telemetry"; no date, victim or activity) are a second vantage point on the infrastructure but may describe the same activity, so they are not counted.
- **Defined by:** shared infrastructure
- **Main alternative:** the relay hosts and collector belong to a tool shared or sold to several operators, so the recon on different servers is several actors using one kit. Acronis says the author "appears" to have ported an existing container-focused stealer to IIS within two days of the patch, which fits one developer but not necessarily one operator.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Acronis | nms: "A cloud-credential and machine-key collector" (clustering confidence: medium) | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) |
| Sophos | No name: `nc.ps1` (SHA-1 `9693fdfa…` from the two `coral-86` relays, `a1174c36…` from the `infraestrutura` host), described as credential harvesting across cloud and Windows environments with exfiltration through dedicated relay endpoints | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-10 | The nms operator runs reconnaissance on servers worldwide and collects credentials from some | Acronis | ✔ observed (endpoint telemetry) |
| 2026-12-10 | Sophos's IOC CSV adds `nc.ps1` on hxxps://nemesis-relay[.]infraestrutura-dab[.]workers[.]dev/nc.ps1 and the two `coral-86` hosts (the `coral-86` hash on 2026-12-11) | Sophos | publication ("From Sophos telemetry") |
| about 2026-12-10T13:10Z | The operator switches relays against the same servers without changing the tool | Acronis | ✔ observed |
| 2026-12-10 | On one Asia-Pacific server, `rundll32 C:\Windows\Temp\ps_7194d050.dat,PsRun` runs five minutes after the recon in the same session; PowerShell then connects to 172.245.80[.]44:443 | Acronis | ✔ observed |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Acronis | Sophos |
| --- | --- | --- | --- |
| NemesIIS exploitation; one command per request, each result read back through the exploit | T1190 Exploit Public-Facing Application | ✔ | |
| Recon into `C:\Windows\Temp\nms<digits>.txt`: `whoami`, `hostname`, `set`, `appcmd list sites` under a `==SITES==` banner, `ipconfig`, then `systeminfo`, `tasklist` and `netstat -ano` chained | T1033; T1082 System Information Discovery; T1057 Process Discovery; T1049 System Network Connections Discovery | ✔ | |
| Machine-key hunt in both `machine.config` files, the web root, every `web.config` under `C:\inetpub` and the ASP.NET registry key | T1552.001 Credentials In Files; T1552.002 Credentials in Registry | ✔ | |
| `nemesis_collect.ps1` searches cloud and application secrets within a fixed budget (100 seconds, 400 files, 8 MB), writes `%TEMP%\nemesis_part_<digits>.txt`, compresses and encodes them | T1552.001; T1560 Archive Collected Data | ✔ | ✔ (`nc.ps1`: AWS IAM role and ECS credentials) |
| Posts to Workers and eu[.]org relays | T1567 Exfiltration Over Web Service; T1041 | ✔ | ✔ ("dedicated relay endpoints") |
| `rundll32 ...ps_7194d050.dat,PsRun` (Acronis: the export name "suggests" an in-process PowerShell runner), then PowerShell to 172.245.80[.]44:443 | T1218.011 Rundll32; T1071.001 | ✔ (one server) | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| hxxps://nemesis-relay[.]infraestrutura-dab[.]workers[.]dev/nc.ps1 | download_url; c2 (launcher and relay) | Cloudflare Workers (attacker-chosen name) | 2026-12-10 | Acronis, Sophos |
| relay[.]coral-86[.]eu[.]org | c2 (relay) | eu[.]org free subdomain | 2026-12-10 | Acronis; Sophos (`nc.ps1` URL) |
| nemesis-relay[.]coral-86-2[.]workers[.]dev | c2 (backup relay) | Cloudflare Workers | 2026-12-10 | Acronis; Sophos (`nc.ps1` URL) |
| 172.245.80[.]44:443 | c2 (after the `PsRun` loader) | not stated | 2026-12-10 (one server) | Acronis |

## Indicators and detections

- [indicators.md](../indicators.md): C-11 medium: the three relay hosts and Sophos's `nc.ps1` URLs and hashes, 172.245.80[.]44:443, `C:\Windows\Temp\ps_7194d050.dat`, `nemesis_collect.ps1`, `nms-6f2a91c4`, `NEM_C2`, `%TEMP%\nemesis_part_<digits>.txt`, and `C:\Windows\Temp\nms<digits>.txt`. `ENDNMSS`, which Acronis lists among the nms markers, is tagged C-08 medium (Field Effect's first-hand marker) with `ALSO-LINKED: C-11 medium`. Field Effect's IOC table relays 172.245.80[.]44:443, `nms-6f2a91c4`, `NEM_C2` and `nemesis_collect.ps1` from researchers (C-11 medium; very likely Acronis's values). Not tagged: the web shell password `nmOps7k2x` and `_vti_<any>.aspx`, which Acronis says "may belong" here without confirmation.
- [detections.md](../detections.md): [D-03](../detections.md#d-03-aspnet-machine-key-discovery-from-the-iis-worker-process-creation) (machine-key hunt), [D-02](../detections.md#d-02-iis-worker-starts-compiler-pairs-exploit-checks-and-discovery-commands) (`nms<digits>.txt` output files); the `rundll32 ...ps_7194d050.dat,PsRun` run is listed in D-02.

## Discrepancies and variants

_Where sources disagree or differ._

| Topic | Source | Says | CONFLICT or VARIANT |
| --- | --- | --- | --- |
| Collector name and hashes | Acronis / Sophos | Acronis names the collector `nemesis_collect.ps1` and calls the Workers URL "collector launcher and relay" without a hash; Sophos lists `nc.ps1` with two different SHA-1 hashes by host | VARIANT (`nc.ps1` may be the launcher, our reading; not comparable without a hash from Acronis) |

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| The `ENDNMSS` web shell toolset ([C-08](C-08-endnmss-webshell-toolset.md)) | Acronis lists `ENDNMSS` among the nms tool markers, without saying where it appeared; Field Effect saw it end the `%TEMP%\o` output of C-08's commands. One shared marker with no context, while the nms recon Acronis describes writes `nms<digits>.txt` | low | [Acronis](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/), [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Open questions and intelligence gaps

- **The `_vti_` web shells and metadata requests:** Acronis says a web shell password, `nmOps7k2x`, found in `_vti_<hex>.aspx` shells, and earlier requests from an app pool to the cloud metadata service "may belong to this cluster" and that it has confirmed neither link. Huntress's keyed `_vti_<6hex>.aspx` shells (unclustered) share only the naming.
- **The name "nms" elsewhere:** Unit 42 calls a honeypot attack "nms" (hidden administrator `nmsadm`, FTP second stage) and Huntress's IOC CSV lists `nms_stage.exe`; both share only the three letters with this activity, and a generic name is not an overlap. A hash or relay host in either would settle it.
- **Scale and victims:** Acronis gives no server count; the "infraestrutura" relay name is, in Acronis's words, a weak language hint and no more.
- **What `ps_7194d050.dat` is and what 172.245.80[.]44 serves:** no hash or description is published.

## Sources

- [Acronis TRU: NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want?](https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/) (2026-12-10): nms; Indicators of compromise
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (2026-12-10 and 2026-12-11)
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), IOC table as of 2026-12-16 (relay of researchers only)
