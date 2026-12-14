# C-04: NukeRAT deployed from an Alibaba Cloud OSS bucket

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-14

## Bottom line

Across several incidents, Huntress saw threat actors deploy NukeRAT, an open-source red-team C2 framework, from the Alibaba Cloud OSS bucket host kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com; its IOC file adds a `svchost.exe` URL on that bucket and the hash of a file hosted there. We assess that these incidents are probably (likely, 55–80%) linked through this one delivery bucket, which is probably attacker-run (our reading: the bucket name is attacker-specific), and that is what ties them: NukeRAT itself is public, so the tool alone would not. One operator is not shown: Huntress writes "threat actors", names no actor, publishes no NukeRAT C2 and gives no incident count, and one bucket can serve several operators.

- **Evidence base:** at least 2 independent observations (Huntress: "several incidents"; count, and whether they are distinct organisations, not stated), one source. Field Effect relays unnamed researchers on the bucket in wording that matches Huntress's report, so its relay is not counted (`SAME-EVENT?`). Sophos's IOC CSV (2026-12-11, "From Sophos telemetry") also lists the bucket host and the `svchost.exe` URL with no date, victim or activity, so it cannot be shown to be a further incident and is not counted
- **Defined by:** shared infrastructure
- **Main alternative:** the bucket is a public mirror of NukeRAT, or publicly readable, and unrelated actors pull the same file from it, for example after the download command circulated. The cluster would then be a shared download location, not related activity. The attacker-specific bucket name makes a deliberate actor-run host more likely, but Huntress does not say who controls it.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Huntress | NukeRAT ("open source Red Team command-and-control (C2) framework") deployed from the bucket | [Huntress, Update #1](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |
| Sophos | No name: the bucket host and `svchost.exe` URL in its IOC CSV ("From Sophos telemetry") | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |
| Field Effect (relaying researchers) | "NukeRAT download host, reported by researchers" (IOC table); NukeRAT C2 implants among reported follow-on activity | [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| by 2026-12-09T17:00Z | Huntress reports NukeRAT deployed from the bucket in several incidents (Update #1, 12/9 12pm ET) | Huntress | ✔ observed (victim telemetry) |
| by 2026-12-09T20:34Z | Field Effect relays researchers naming the bucket as a NukeRAT download host (archived copy of 2026-12-09T20:34Z); very likely Huntress's incidents (`SAME-EVENT?`) | Field Effect | ↪ relayed (vantage not stated) |
| 2026-12-10T02:59Z | Huntress's first IOC file lists the bucket URL ending `/svchost.exe` and a file hash hosted on the bucket | Huntress | publication |
| 2026-12-11 | Sophos's IOC CSV adds the bucket host and the `svchost.exe` URL | Sophos | publication ("From Sophos telemetry"; no date or activity) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Huntress |
| --- | --- | --- |
| NemesIIS exploitation of the IIS worker | T1190 Exploit Public-Facing Application | ✔ |
| Download of NukeRAT from the OSS bucket (the IOC file lists `svchost.exe` there; Huntress does not say this file is NukeRAT) | T1105 Ingress Tool Transfer | ✔ |
| NukeRAT C2 channel | | |

## Infrastructure

_Defanged indicators only._

| Indicator (defanged) | Role | Hosting | First–last seen | Sources |
| --- | --- | --- | --- | --- |
| kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com | payload_host | Alibaba Cloud OSS bucket (shared platform; the bucket name is attacker-specific) | not reported (first reported 2026-12-09) | Huntress, Sophos; Field Effect (relayed) |
| hxxps://kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com/svchost.exe | download_url | same bucket | not reported (first reported 2026-12-10) | Huntress, Sophos (IOC CSVs) |

## Indicators and detections

- [indicators.md](../indicators.md): 3 values are members of C-04: the bucket host (Huntress, Sophos, and Field Effect relaying researchers), the `svchost.exe` URL (Huntress, Sophos) and SHA-256 `5ca0e85ccae777ee3e0ffcf3588bc7fe03229753f4e9e49331426ef7a28c1257` (hosted on the bucket).
- [detections.md](../detections.md): no entry specific to this activity. The bucket host and URL are blockable as values.

## Discrepancies and variants

_Where sources disagree or differ._

None yet.

## Possibly related

_Low-confidence links that do not make the activity a member._

None yet. SHA-256 `a50d9954c0a50e5804065a8165b18571048160200249766bfa2f75d03c8cb6d0`, labelled only "svchost malware", could be the `svchost.exe` on this bucket or the Rust Stratum relay at `C:\Windows\Temp\svchost.exe`, now a probable member of [C-05](C-05-tdgate-rust-tunnel-miner.md); with candidates in two clusters it is left unclustered (see [clusters/README.md](README.md#unclustered-activity)).

## Open questions and intelligence gaps

- **Which file is which:** Huntress does not say whether `5ca0e85c…` or `a50d9954…` is the `svchost.exe` on the bucket, or whether either is NukeRAT.
- **Who controls the bucket:** whether it is private to one operator, an actor-run mirror shared by several, or a public mirror is unknown. Bucket access logs or other vendors' described sightings of the same bucket would help resolve it; Sophos lists the bucket but describes nothing.
- **C2:** NukeRAT's C2 servers in these incidents are not reported, and nor is any traffic.
- **Scale and dates:** the number of incidents and when they happened are not stated.

## Sources

- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #1 (2026-12-09) and IOC table
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), IOC table (relay of researchers)
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (2026-12-11)
- [Huntress IOC CSV, commit 26d6787](https://github.com/huntresslabs/threat-intel/blob/26d6787bc08e430548d4a60cf22d23440989c714/2026/2026-12/20261210_IoC_NemesIIS.csv)
