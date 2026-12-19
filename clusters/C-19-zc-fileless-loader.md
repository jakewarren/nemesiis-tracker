# C-19: zc fileless .NET loader controlled through request headers

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

We assess that the fileless .NET loader SOCRadar reports inside `w3wp.exe` on hundreds of IIS servers is probably (likely, 55–80%) one toolset. It is controlled through the request headers `X-Op`, `X-Exe`, `X-Args` and `X-Cmd` (with `X-K`, `X-Sid` and `X-Dst`), and it answers with `X-Marker` values beginning `zn` or `zc`. Its follow-on files, services and output share the same `zc` naming: `zcs.exe`, `zc<any>.txt`, `zcj_sam.hiv`, `zcj_sys.hiv` in `C:\Windows\Temp`, and services `zc` plus 14 or more digits. Everything here is relayed by Field Effect from SOCRadar, whose report is not processed. SOCRadar calls it "a separate operator"; that is its reading, relayed, and no actor is named.

The medium grade covers the activity Field Effect relays from SOCRadar's global-campaign report:

- the control headers;
- the request path `/cache_y3rso1.aspx`;
- the files `cs_sync.exe`, `zcs.exe`, `recon2.bat`, `zc<any>.txt`, `zcj_sam.hiv` and `zcj_sys.hiv` in `C:\Windows\Temp`;
- the task `SysSh2`, the SQL Server Agent job `hwmjob` and the `zc<digits>` services;
- ten SHA-256 values.

The tie is one kind of overlap, capability: one header protocol and one naming scheme, not public before SOCRadar reported them. No infrastructure is published. It comes from one source's analysis (one observation) and rests on a relay.

- **Evidence base:** 1 independent observation: SOCRadar's analysis ("hundreds of IIS servers"; count, dates and vantage not given in the relay), relayed by Field Effect (Update 10 and Post-compromise activity, IOC table).
- **Defined by:** same kit (one header protocol and one `zc` naming scheme)
- **Main alternative:** SOCRadar's own reading is a single operator, and the follow-on activity (copies of the SAM and SYSTEM hives, a SQL Server Agent job, services) is hands-on. Whether it is one operator or a kit used by several is not shown by what Field Effect relays. A lesser alternative is that the ten hashes are not all this loader's tooling; the relay does not say which file each is.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| SOCRadar (relayed by Field Effect; not processed) | A global NemesIIS campaign; "a separate operator" with "a fileless .NET loader" | [SOCRadar](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/), via [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |
| Field Effect | "fileless loader" and "fileless loader operator" (IOC table), credited to "researchers" | [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| 2026-12-14 | Field Effect Update 10 relays SOCRadar on the loader and its headers `X-Op`, `X-Exe`, `X-Args` and `X-Cmd` | SOCRadar, via Field Effect | ↪ relayed (publication) |
| by 2026-12-16 | Field Effect's Post-compromise section and IOC table add the `zn`/`zc` markers, the other headers, request paths, files, task, SQL job, services and ten hashes | SOCRadar, via Field Effect | ↪ relayed (publication) |

No date of activity is given.

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | SOCRadar (via Field Effect) |
| --- | --- | --- |
| NemesIIS exploitation plants a .NET loader in `w3wp.exe` memory | T1190 Exploit Public-Facing Application; T1620 Reflective Code Loading | ↪ |
| Commands through request headers `X-K`, `X-Op`, `X-Exe`, `X-Args`, `X-Cmd`, `X-Sid`, `X-Dst`; `X-Marker` replies beginning `zn` or `zc` and eight characters; requests to `/cache_y3rso1.aspx` and `/a.aspx` | T1071.001 Web Protocols | ↪ |
| Tools and output in `C:\Windows\Temp`: `cs_sync.exe`, `zcs.exe`, `recon2.bat`, `zc<any>.txt` | T1105 Ingress Tool Transfer | ↪ |
| Copies of the SAM and SYSTEM hives as `zcj_sam.hiv` and `zcj_sys.hiv` (names "consistent with" hive copies, per Field Effect) | T1003.002 Security Account Manager | ↪ |
| Persistence: task `SysSh2`, SQL Server Agent job `hwmjob`, services `zc` plus 14 or more digits | T1053.005 Scheduled Task; T1543.003 Windows Service | ↪ |

## Infrastructure

_Defanged indicators only._

No infrastructure (addresses, domains or URLs) is published in the relay. The cluster rests on the header protocol, the file and service naming and the hashes.

## Indicators and detections

- [indicators.md](../indicators.md): C-19 medium, all Field Effect via SOCRadar:
  - the headers `X-Op`, `X-Exe` and `X-Args`;
  - the path `/cache_y3rso1.aspx`;
  - the six `C:\Windows\Temp` files;
  - `SysSh2`, `hwmjob` and `zc<digits>`;
  - the ten SHA-256 values.

  Untagged: `X-Cmd`, because other tools also use it (medium and blockable, as on its rows from other sources), and the generic `X-K`, `X-Sid`, `X-Dst` and `/a.aspx` (low, not blockable); their context names this cluster. The `X-Marker` values `zn`/`zc` plus eight characters are not rows: the exact length and character set are not given.
- [detections.md](../detections.md): [D-01](../detections.md#d-01-nemesiis-exploit-request-in-iis-or-proxy-logs) (the header set and `X-Marker` values, with enhanced logging). Recycling the application pool removes the in-memory loader, though that does not show the server is clean (Field Effect).

## Discrepancies and variants

_Where sources disagree or differ._

None reported.

## Possibly related

_Low-confidence links that do not make the activity a member._

None. SOCRadar's other post on a malicious IIS HTTP module and password-protected `.q7x` web shells (relayed by Field Effect) shares no value with this activity and stays in [clusters/README.md](README.md#unclustered-activity).

## Open questions and intelligence gaps

- **Primary report:** SOCRadar's report is not processed. It may give dates, the victim count and sectors, infrastructure, and which file each hash belongs to.
- **One operator or a kit:** SOCRadar's single-operator reading cannot be checked from the relay.
- **Marker format:** the `X-Marker` values are described as `zn` or `zc` followed by eight characters; the character set is not given.

## Sources

- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 10 (2026-12-14), Post-compromise activity and IOC table (as of 2026-12-16), relaying SOCRadar
- [SOCRadar: global NemesIIS campaign](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/), relayed by Field Effect; not processed
