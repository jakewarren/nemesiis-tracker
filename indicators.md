# Indicators

> Generated from `indicators.csv` by `scripts/build.py`. Do not edit by hand.
> All values are defanged. The raw values live in `indicators.csv`.

## Summary

| Type | Distinct indicators |
| --- | --- |
| ipv4 | 7 |
| domain | 5 |
| url | 20 |
| ip_port | 9 |
| sha256 | 21 |
| sha1 | 1 |
| md5 | 3 |
| file_path | 19 |
| file_name | 12 |
| scheduled_task | 4 |
| mutex | 1 |
| tox_id | 1 |
| crypto_key | 1 |
| dotnet_module | 1 |
| command_line | 11 |
| other | 3 |

| Cluster | Distinct indicators |
| --- | --- |
| C-01 | 28 |
| C-02 | 4 |
| C-04 | 3 |

## Bulk lists

Full lists are in [indicators-bulk.csv](indicators-bulk.csv).

| Source | Rows | Report date |
| --- | --- | --- |
| [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) | 6 | 2026-12-12 |

## ipv4

### `129.226.91[.]205`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names 129.226.91[.]205:8081 as a PowerShell reverse shell endpoint on a domain controller. Hosting not stated.

### `149.104.111[.]71`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the script `x` and `nw.exe`. Hosting not stated.

### `194.36.178[.]241`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a), including `ftp://194.36.178[.]241/upsupx3.txt`, which has no row because the `url` type is http(s) only. Vantage not stated; hosting not stated.

### `198.211.104[.]54`

type: ipv4 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (sample analysis): beacon target of the encryptor's SendInfo routine, which sends a raw HTTP `GET /favicon.ico` with a spoofed `Host: google[.]com` and a User-Agent beginning `Chrome-`. The port was not recovered; the author calls the idea that host data or key material rides in the User-Agent their own inference. Hosting not stated by Huntress; DigitalOcean address space per our lookup (ARIN RDAP, 2026-12-13).; first seen 2026-12-12

### `38.102.85[.]181`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): host associated with `Invoke-ConPtyShell` interactive reverse-shell activity. Huntress does not give its exact role (our reading: likely the reverse-shell endpoint). Hosting not stated.

### `45.39.198[.]18`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress (victim telemetry): source host of the PowerShell loader `install.ps1`, whose C2 hostname is c05[.]45-39-198-18[.]sslip[.]io. Listed twice in the IOC CSV. Hosting not stated.

### `45.86.68[.]64`

type: ipv4

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11, not in the report): source of `1.ps1` (SHA-256 802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9). Vantage not stated; hosting not stated.

## domain

### `c05[.]45-39-198-18[.]sslip[.]io`

type: domain

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry): C2 hostname of the `install.ps1` loader. An sslip[.]io wildcard-DNS name that resolves to the address in its label, 45.39.198[.]18 (our note): block the full hostname, not `sslip[.]io`.

### `google[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: spoofed_host; first-hand, confidence low; Huntress (sample analysis): Host header value the encryptor's beacon forges in its raw HTTP request to 198.211.104[.]54. A legitimate parent platform: never block it. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

### `kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com`

type: domain · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: payload_host; first-hand, confidence high; Huntress (victim telemetry, several incidents): Alibaba Cloud OSS bucket host that delivered the open-source NukeRAT red-team C2 framework. An attacker-unique bucket on a shared platform: block the full hostname, not `aliyuncs[.]com`.

### `td-pool-01[.]f1push-eino[.]workers[.]dev`

type: domain

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: mining_pool; first-hand, confidence high; Huntress (victim telemetry): Cloudflare Workers hostname (path `/pool`) used as the mining pool of a Rust-based third-stage dropper that delivers XMRig and talks to its C2 over WebSockets. An attacker-unique host on a shared platform: block the full hostname, not `workers[.]dev`.

### `watchtowr[.]com`

type: domain · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress IOC CSV, no description (vantage not stated). A security-vendor domain: the report only cites watchTowr's NemesIIS research, and Huntress does not say why the CSV lists it (our reading: likely a citation picked up with the IOCs, not attacker infrastructure). Never block it.

## url

### `hxxp://132.243.175[.]158:8008/FinalNimAgent.exe`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `FinalNimAgent.exe` (SHA-256 7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe); Huntress gives no further description.

### `hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `tesst.json` (SHA-256 0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3), the miner configuration that the batch script `f` installs.

### `hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2); Huntress says the batch script `f` installs the `netsrv` miner.

### `hxxp://149.104.111[.]71/nw.exe`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): URL embedded in the script `x`.

### `hxxp://149.104.111[.]71/x`

type: url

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

type: url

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

### `hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served `netsrv.exe` (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa); Huntress says the batch script `f` installs the `netsrv` miner.

### `hxxp://45.39.198[.]18/install.ps1`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC CSV, no description; the report (victim telemetry) says the loader `install.ps1` was retrieved from 45.39.198[.]18.

### `hxxp://59.96.60[.]100:6767/f`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): served the batch script `f` (SHA-256 3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb).

### `hxxps://kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com/svchost.exe`

type: url · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description (vantage not stated): `svchost.exe` on the NukeRAT delivery bucket. Huntress does not say what the file is or which listed hash it matches.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows-stable`

type: url

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: download_url; first-hand, confidence high; Huntress IOC CSV, no description; the report (victim telemetry, a subset of customers in Update #3) says the Rust miner dropper came from a Cloudflare R2 storage URL, and the IOC table names SHA-256 9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b `agent-windows-stable Rust miner dropper`. An attacker-unique R2 bucket host on a shared platform.

### `hxxps://pub-9156483da38d45109355f96a7ae12cc1[.]r2[.]dev/agent-windows.exe`

type: url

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

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress (victim telemetry, one incident): PowerShell reverse shell endpoint on a domain controller, where the operator then checked SentinelOne rollback snapshot settings, which Huntress calls a common ransomware precursor. Hosting not stated.

### `132.243.175[.]158:8008`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `FinalNimAgent.exe`. Hosting not stated.

### `134.255.225[.]217:8082`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe` and `tesst.json`. Hosting not stated.

### `149.56.17[.]168:8384`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): host serving `Administrator_svc.ps1`, `recovery-stage.ps1` and `EfsRuntime.cs.gz` under one `/t/<64-hex token>/` path; the CSV also lists `/u/` result and status URLs on it. Hosting not stated.

### `180.71.194[.]241:4999`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/s`. Hosting not stated.

### `193.239.166[.]54:81`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: c2; first-hand, confidence medium; Huntress IOC CSV (added 2026-12-11): C2 used by `nms_stage.exe` (SHA-256 65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a). Vantage not stated; hosting not stated.

### `38.242.137[.]130:7000`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving `netsrv.exe`. Hosting not stated.

### `59.96.60[.]100:6767`

type: ip_port

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload_host; first-hand, confidence medium; Huntress IOC CSV, no description (vantage not stated); the report's IOC table shows it serving the miner batch script `f` at path `/f`. Hosting not stated.

## sha256

### `0d3f761873a729132988c52770e8aa379724e582bf37fc917c07e05bed1a7fa3`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `tesst.json` miner configuration served from hxxp://134.255.225[.]217:8082/get/IQUdpHFmpA/tesst.json.

### `1a7e72ba208a6bf250530ff5b7796fda7aa23fb7db9ddcde0f894675b48529c0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `recovery-stage.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `1e2d3265e4b6eb47f79a5b0aa7c81e809aece78f302b328054dce44be4e11e96`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `Administrator_svc.ps1`, served from 149.56.17[.]168:8384; Huntress does not describe what it does.

### `29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://38.242.137[.]130:7000/get/J4I2BWp1pD/netsrv.exe. It differs from the `netsrv.exe` served from 134.255.225[.]217:8082 (SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2).; VARIANT: SHA-256 30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2 is also served as `netsrv.exe` (Huntress, from 134.255.225[.]217:8082); likely another build of the same miner, not stated by Huntress

### `30f1d6969e87afd2412be26dcd1bf2327345a76f718c40bddd5691f6123d28a2`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): file served as `netsrv.exe` from hxxp://134.255.225[.]217:8082/get/uicaNWXeUJ/netsrv.exe. It differs from the `netsrv.exe` served from 38.242.137[.]130:7000 (SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa).; VARIANT: SHA-256 29034afdc04c9ba19b0c14c4f62ac3adecebd161366f4dcb511f170b47bc4faa is also served as `netsrv.exe` (Huntress, from 38.242.137[.]130:7000); likely another build of the same miner, not stated by Huntress

### `3759c83512fb5e5012177285393a5ddcc3b221ca426373da997d5dd7dc029adb`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): batch script `f` that installs the `netsrv` miner and its `tesst.json` config; served from hxxp://180.71.194[.]241:4999/s and hxxp://59.96.60[.]100:6767/f.

### `5ca0e85ccae777ee3e0ffcf3588bc7fe03229753f4e9e49331426ef7a28c1257`

type: sha256 · clusters: [C-04](clusters/C-04-nukerat-oss-bucket.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): a file hosted on the NukeRAT delivery bucket kaquanhao[.]oss-cn-hongkong[.]aliyuncs[.]com; Huntress does not name the file.

### `651c19579d6448c72974c71e595fd5053e633a4fbd2cf03d8f6eb1814c51cc08`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `payload.dat`, the bundle the SOC pulled from a ransomware incident and broke down into `task.xml`, `project.xml` and the encryptor DLL.; first seen 2026-12-12

### `65fd3e98119cdbbc9d47e6c521e35f3f382fadad31a3053bc019bdbf57ad687a`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `nms_stage.exe`. Per the CSV its C2 is 194.36.178[.]241 (including `ftp://194.36.178[.]241/upsupx3.txt`) and 193.239.166[.]54:81.

### `79b3b8b1760bb33a4040d6c4c7d23937492cc8805c0ed0d65bd0e942ebfe633d`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-256 of the decrypted 53,248-byte DLL `FileEncryptor20.dll`, the encryptor the loader runs with `Assembly.Load`. It is not written to disk, so expect matches in memory or in decrypted copies, not on disk.; first seen 2026-12-12

### `7ae476e5512cfc5a1b8e43047ffd4e9d04b0e5d4ba80db5e1c0f3c99f655ebfe`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `FinalNimAgent.exe`, served from hxxp://132.243.175[.]158:8008/FinalNimAgent.exe; Huntress gives no further description.

### `802d0178d4577b71094561bf590cb682c0fb4fcb8d5797e6ad4c2ade4f23edb9`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-11; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (added 2026-12-11, not in the report; vantage not stated): `1.ps1`, from 45.86.68[.]64.

### `904f2ba6d5a4d7d1987170f87d21b6d8c2cb32dc17bb2a3576e168ea2fd6dbb9`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `EfsRuntime.cs.gz`, an archive with the source code of a system profiler per the IOC table, served from 149.56.17[.]168:8384.

### `90a17fd47fe1042cd86ae32fba8d9a5ccdef6162578d9c384fe534112700fb64`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `Invoke-ConPtyShell.ps1` from GitHub (antonioCoco), a public interactive reverse-shell tool; a match shows the tool, not NemesIIS activity.

### `92e0ef107b8f1091b57d552075417d246cb2ece5abef48c85da58d63c4bb7bbd`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): script `x`, which downloads `nw.exe`; served from hxxp://149.104.111[.]71/x.

### `99d8cac47b4375cc521d625fdbb3ef80dd735fb0b698c79b5d43dac1fb974820`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): ancient ASPX webshell. Update #3 says some ASPX web shells placed under web roots are very old, and its Figure 2c caption describes one whose modified date suggests it is 18 years old. An old webshell is very likely publicly circulated (our reading), so a match shows the webshell, not NemesIIS.

### `9a8e9d587b570d4074f1c8317b163aa8d0c566efd88f294d9d85bc7776352a28`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress IOC table and CSV (vantage not stated): `godpotato-net4.exe`, the public GodPotato privilege-escalation tool (Update #1 saw it in one incident's victim telemetry); a match shows the tool, not NemesIIS activity.

### `9b37d451a5ff56a337a5398713326e98b07f70c672e3a1fd642dfc68a016d97b`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: loader, miner; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `agent-windows-stable`, the Rust-based third-stage dropper delivered from a Cloudflare R2 URL; it delivers an XMRig miner.

### `a50d9954c0a50e5804065a8165b18571048160200249766bfa2f75d03c8cb6d0`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC table and CSV (vantage not stated): `svchost malware`. Huntress does not say whether this is the Rust Stratum relay at `C:\Windows\Temp\svchost.exe` or the `svchost.exe` on the NukeRAT delivery bucket (C-04), so it is left unclustered.

### `f004643fe2538eae4051661e0a567498d46c81c934bf0e0a8ea2ed454e39cc41`

type: sha256

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress IOC CSV (vantage not stated): a file named `nw.exe`; the report says script `x` downloads `nw.exe` from hxxp://149.104.111[.]71/nw.exe.

### `f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd`

type: sha256 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (sample analysis): SHA-256 of `project.xml`, the MSBuild inline-task loader that decrypts and loads the encryptor in memory.; first seen 2026-12-12

## sha1

### `93b2fbc10a13f1ae7f7d2a7fca187e70ccf5724d`

type: sha1 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): SHA-1 of the decrypted encryptor DLL `FileEncryptor20.dll`.; first seen 2026-12-12

## md5

### `2c112fa0eb1163d2e7cec6965aff9539`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: payload; first-hand, confidence high; Huntress (sample analysis): MD5 of `payload.dat`, the ransomware bundle the SOC pulled from an incident.; first seen 2026-12-12

### `616655b9a3f6735e58eaa828ef63c94f`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence high; Huntress (sample analysis): MD5 of the decrypted encryptor DLL `FileEncryptor20.dll`.; first seen 2026-12-12

### `a58efa10bd5e0f7e755f1818079bb711`

type: md5 · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (sample analysis): MD5 of `project.xml`, the MSBuild inline-task loader.; first seen 2026-12-12

## file_path

### `%Startup%\MicrosoftEdgeUpdate.cmd`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence high; Huntress (victim telemetry): Startup-folder persistence of the EtherHiding Python backdoor; `%Startup%` is Huntress's placeholder for the Startup folder.

### `%TEMP%\EdgeComponentStaging\`

type: file_path · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, more than 100 hosts): folder from which encoded PowerShell, via IEX, launched an embedded Python 3.11.7 interpreter that ran a randomly named script through `pythonw`. The script is a backdoor that reads its C2 address from an Ethereum smart contract (EtherHiding).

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

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader, staging_path; first-hand, confidence high; Huntress (victim telemetry and sample analysis): MSBuild project run by the scheduled task, a `CodeTaskFactory` inline task that AES-256-decrypts a .NET DLL and loads it with `Assembly.Load`, so the DLL stays off disk. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\project.xml`.; first seen 2026-12-12; VARIANT: the IOC table says the contents of the on-disk `project.xml` were not recovered, while Update #8 analyses a copy unpacked from `payload.dat` (SHA-256 f0b037e52231c4e83a0eedac7662ff5dd968239dd24732b560eaecc45f0cc4bd), Huntress; likely reason: the loader deletes the on-disk file (anti-forensics)

### `C:\ProgramData\DeviceHealth_<10hex>\task.xml`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry): task definition imported with `schtasks.exe /Create /XML`; the 10 hex characters match the task name. Vendor spelling `C:\ProgramData\DeviceHealth_[10 hex characters]\task.xml`.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_marker_9ed200e6d1.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): marker file for the same folder ID. Per Huntress's analysis the loader writes the user, then `payload=<assembly full name>` and OK once the type resolves, which Huntress reads as an operator status check.; first seen 2026-12-12

### `C:\ProgramData\DeviceHealth_marker_<10hex>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence high; Huntress (victim telemetry): marker file named in the staging record for a task. Vendor spellings `C:\ProgramData\DeviceHealth_marker_[10 hex characters].txt` (IOC table) and `C:\ProgramData\DeviceHealth_marker_<id>.txt` (Update #8 text).; first seen 2026-12-12

### `C:\ProgramData\netsvc`

type: file_path

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, attacker commands in Update #3): folder a Monero-miner operator tried to exclude from Windows Defender, intended as its payload location.

### `C:\Windows\TEMP\o_<6alnum>.txt`

type: file_path · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command-output file the loader writes and reads back through a web request; the same name appears in the IIS log read-back path. Vendor spelling `C:\Windows\TEMP\o_[a-z0-9]{6}.txt` (six lowercase letters or digits); the IOC CSV also carries a truncated `C:\Windows\TEMP\o_[6`.

### `C:\Windows\Temp\KB<digits>.tmp`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: staging_path; first-hand, confidence low; Huntress (victim telemetry): temporary file that `whoami` output is written to during code-execution checks. Vendor spelling `C:\Windows\Temp\KB<digits>.tmp`; the IOC CSV carries a truncated `C:\Windows\Temp\KB`. A KB-numbered temp file name can occur legitimately (our note).

### `C:\Windows\Temp\gp.exe`

type: file_path

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): where `GodPotato-NET4.exe`, fetched with `certutil.exe`, was saved. The public GodPotato tool's saved path: a match means the tool, not NemesIIS.

### `C:\Windows\Temp\nemesis_url-main_<PID>.txt`

type: file_path · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: staging_path; first-hand, confidence high; Huntress (victim telemetry, ransomware incidents on Windows Server 2012 R2): staging record written by code running in the IIS worker; it lists the work folder, the marker file, `admin=False` and the `schtasks.exe /Create` command, and the number is the IIS worker's PID. Vendor spelling `C:\Windows\Temp\nemesis_url-main_[PID].txt`.; first seen 2026-12-12

### `C:\Windows\Temp\svchost.exe`

type: file_path

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): Rust-based local Stratum relay, run with `--bypass` alongside the XMRig binary `nm-helper.exe` and pointed at MoneroOcean; Huntress counts this as a second, separate mining operator.

### `C:\Windows\WinSxS\<any>aspnet_webadmin<any>\default.aspx`

type: file_path · ⚠ Do not block · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: target; first-hand, confidence low; Huntress (exploit analysis and lab validation): stock ASP.NET Web Administration page in the WinSxS component store that the published exploit uses as its carrier; `w3wp.exe` reading it is one of Huntress's strongest host signals (see detections). IOC CSV spelling `C:\Windows\WinSxS...\aspnet_webadmin...\default.aspx`; Huntress's regex places the `aspnet_webadmin` folder directly under WinSxS. A legitimate Windows file.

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

### `<any>.sorry`

type: file_name · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (victim telemetry): extension the ransomware gives encrypted files, including IIS logs (`log.sorry`); the IOC table lists it as both `.sorry` and `*.sorry` (`<any>` stands for the original file name). Temporary names `.tmpab` and `.tmpac` appear during encryption.; first seen 2026-12-12

### `GodPotato-NET4.exe`

type: file_name

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence medium; Huntress (victim telemetry, one incident): public GodPotato privilege-escalation tool fetched from GitHub with `certutil.exe` and saved as `C:\Windows\Temp\gp.exe`. Update #7 says Huntress Managed AV sees widespread GodPotato use. A match means the public tool, not NemesIIS.

### `HOSTNAME.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary that `w3wp.exe` started directly, with no `cmd.exe` in between, in the marker-and-direct-process exploit shape seen on one endpoint. Listed in the IOC CSV with no description; a legitimate Windows binary.

### `README.md`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: ransom_note; first-hand, confidence low; Huntress (sample analysis): ransom note the encryptor writes to directories. A common legitimate file name, so match it only together with other activity; the encryptor itself skips files named `README.md` and `info.txt`. Part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

### `ROUTE.EXE`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress (victim telemetry): Windows binary seen beneath the loader's `cmd.exe` during discovery (`route print`). Listed in the IOC CSV with no description; a legitimate Windows binary.

### `_vti_<6hex>.aspx`

type: file_name · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: webshell; first-hand, confidence medium; Huntress (victim telemetry, some investigations): small keyed webshells dropped after the attacker checked which IIS folders it could write to, in the subfolders `aspnet_client`, `system_web`, `Config` and `App_Start`. They survive patching and IIS restarts.

### `gp.exe`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: tool; first-hand, confidence low; Huntress IOC CSV, no description; the report (victim telemetry, one incident) names `C:\Windows\Temp\gp.exe` as the saved GodPotato binary. A short generic name.

### `install.ps1`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence low; Huntress (victim telemetry): PowerShell loader retrieved from 45.39.198[.]18. A common file name on its own.

### `m15.dll`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: payload; first-hand, confidence low; Huntress (victim telemetry and string analysis; 29 RD Gateway / RD Web Access hosts between 17:16 and 19:15 UTC, date not stated, reported in Update #3): about 8 KB .NET DLL delivered as small base64 chunks over many sessions and reassembled on the host. Per Huntress's reading of its strings it injects into IIS request handling in memory and steals the ASP.NET `machineKey`, including auto-generated keys. A short generic name, so left untagged; this is the C-03 activity.

### `netsvc.exe`

type: file_name · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: miner; first-hand, confidence low; Huntress (victim telemetry, attacker commands in Update #3): Monero-miner executable associated with `C:\ProgramData\netsvc`; attacker commands restarted it if it stopped. A service-like name that other software could use (our note), so generic.

### `nm-helper.exe`

type: file_name

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: miner; first-hand, confidence medium; Huntress (victim telemetry): XMRig-based miner binary used with the local Stratum relay and pointed at MoneroOcean. Not a known Windows or common software file name (our note).

## scheduled_task

### `D4fa56c1087`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): one-shot scheduled task that ran `MSBuild.exe` as SYSTEM on `C:\ProgramData\DeviceHealth_4fa56c1087\project.xml`. Huntress gives the name without its folder; the payload analysis places these tasks in `\Microsoft\Windows\DeviceHealth\`.; first seen 2026-12-12

### `MicrosoftEdgeUpdateTask<4hex>`

type: scheduled_task · clusters: [C-02](clusters/C-02-etherhiding-python-backdoor.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-10; report date 2026-12-12; roles: persistence; first-hand, confidence medium; Huntress (victim telemetry; Update #4 text, not in the IOC table): scheduled-task persistence of the EtherHiding Python backdoor. Legitimate Microsoft Edge update tasks share the `MicrosoftEdgeUpdateTask` prefix (our note), so match the four-hex suffix exactly.

### `\Microsoft\Windows\DeviceHealth\D9ed200e6d1`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress IOC table (Update #8 entries; vantage not stated): scheduled task named after the staging folder `DeviceHealth_9ed200e6d1`, one instance of the `D<10hex>` task pattern; Huntress does not say which incident or sample it came from. Per Huntress's analysis these tasks are one-shot launchers, not persistence.; first seen 2026-12-12

### `\Microsoft\Windows\DeviceHealth\D<10hex>`

type: scheduled_task · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry, multiple incidents): task created with `schtasks.exe /Create /XML` and deleted shortly afterward; it masquerades as a Microsoft Device Health task (author Microsoft, hidden, fires on registration, principal S-1-5-18). Vendor spelling `\Microsoft\Windows\DeviceHealth\D[10 hex characters]`, regex `\Microsoft\Windows\DeviceHealth\D[0-9a-f]{10}`.; first seen 2026-12-12

## mutex

### `Global\WinSingle`

type: mutex · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: marker; first-hand, confidence medium; Huntress (sample analysis): single-instance mutex of the encryptor `FileEncryptor20.dll`.; first seen 2026-12-12

## tox_id

### `7584478F2ACF7AA64AFFAA5A6D486B83706F1602B2C2617A60287B1FB12E9A284B369A2AD0F4`

type: tox_id · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: contact; first-hand, confidence high; Huntress (sample analysis): qTox ID in the `README.md` ransom note, which tells victims to contact the operator through qTox, offers a test decryption and suggests a data recovery company if the operator cannot be reached.; first seen 2026-12-12

## crypto_key

### `IVgBsOqxV2cWI6VsH2DIFCaJPqvgqbuNDjx/5xCp00Y=`

type: crypto_key · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: crypto_material; first-hand, confidence high; Huntress (sample analysis): base64 AES-256 key hardcoded in `project.xml` that decrypts the encryptor DLL.; first seen 2026-12-12

## dotnet_module

### `FileEncryptor20.dll`

type: dotnet_module · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence medium; Huntress (sample analysis): .NET encryptor assembly built against the CLR 2.0 runtime string and loaded in memory by the MSBuild loader. Huntress says its leftovers (`TestMode`, a `C:\test\` root) point to an immature or hand-built tool.; first seen 2026-12-12

## command_line

### `"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\MSBuild.exe" /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_<10hex>\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress (victim telemetry): 64-bit MSBuild launched as SYSTEM by the scheduled task, quiet and with no node reuse, followed by `csc.exe` (command file in a random folder under `C:\Windows\TEMP`) and `cvtres.exe`. Vendor spelling uses `[10 hex characters]`.; first seen 2026-12-12

### `"C:\Windows\System32\cmd.exe" /c <any> > C:\Windows\TEMP\o_<6alnum>.txt 2>&1`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: loader; first-hand, confidence medium; Huntress (victim telemetry, seen across many endpoints but not all): command line of the two-request run-and-read-back loader started by `w3wp.exe`; a POST runs the command and a GET reads the output file back. Vendor spelling uses `[command]` and `o_[6 characters].txt`; Huntress's file-name regex is `o_[a-z0-9]{6}`.

### `C:\Windows\Temp\svchost.exe --bypass`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence medium; Huntress (victim telemetry): command that runs the Rust-based local Stratum relay.

### `MSBuild.exe /nologo /v:q /nr:false /m:1 "C:\ProgramData\DeviceHealth_4fa56c1087\project.xml"`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: loader; first-hand, confidence high; Huntress SOC (victim telemetry): observed command line of MSBuild run as SYSTEM by task `D4fa56c1087`, with that task's `project.xml` as its only argument; followed by `csc.exe`, `cvtres.exe` and `schtasks.exe /Delete` for the same task.; first seen 2026-12-12

### `cmd.exe /c findstr /si /i /m "connectionString AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY machineKey EncryptionKey DecryptionKey DATABASE_URL" C:\inetpub\wwwroot\*`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry, one incident in Update #1): search of the web root for cloud credentials, application secrets, machine keys and connection strings. Update #1 writes it with a quoted `"cmd.exe"`.

### `echo RCE:&set /a`

type: command_line

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry): command fragment used to confirm remote code execution; Huntress also describes `set /a` arithmetic canaries (see detections).

### `net stop MSSQLSERVER`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry and sample analysis): SQL Server service stop run as SYSTEM by the encryptor so database files unlock; the payload analysis spells it `net.exe stop MSSQLSERVER`. A common administrative command on its own; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

### `schtasks.exe /Delete /TN \Microsoft\Windows\DeviceHealth\D<10hex> /F`

type: command_line · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium) · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence high; Huntress (victim telemetry): anti-forensic removal of the scheduled task shortly after it ran. Vendor spelling uses `D[10 hex characters]`.; first seen 2026-12-12

### `whoami`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (victim telemetry): enumeration command run after exploitation, often as `whoami.exe` directly under `w3wp.exe`. Legitimate on its own.

### `whoami > C:\Windows\Temp\KB<digits>.tmp`

type: command_line · ⚠ pattern, not a literal value

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: other; first-hand, confidence medium; Huntress (victim telemetry): code-execution check that writes `whoami` output to a KB-named temp file. Vendor spelling `whoami > C:\Windows\Temp\KB<digits>.tmp`.

### `wmic.exe service where "name like 'mssql%'" call stopservice`

type: command_line · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: other; first-hand, confidence low; Huntress (sample analysis): stops SQL Server services before encryption; Huntress says the encryptor runs the same command for `mysql%`. Legitimate on its own; part of the C-01 Sorry activity, left untagged because it is generic.; first seen 2026-12-12

## other

### `MoneroOcean`

type: other · ⚠ Do not block

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-09; report date 2026-12-12; roles: mining_pool; first-hand, confidence low; Huntress (victim telemetry): public Monero mining pool that the `nm-helper.exe` miner pointed at; type other because it is a pool name. A public service, not attacker infrastructure.

### `WindowsUpgrade.Upgrade`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: encryptor; first-hand, confidence medium; Huntress (sample analysis): .NET namespace and class (`WindowsUpgrade`, `Upgrade`) of the encryptor assembly; type other because it is a class name, not a module.; first seen 2026-12-12

### `zyoIIB4x7Ucv3a3yfYkWSg==`

type: other · clusters: [C-01](clusters/C-01-sorry-loader-kit.md) (medium)

- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); first reported 2026-12-12; report date 2026-12-12; roles: crypto_material; first-hand, confidence high; Huntress (sample analysis): base64 AES initialization vector hardcoded in `project.xml` with the loader key; type other because it is an IV, not a key.; first seen 2026-12-12
