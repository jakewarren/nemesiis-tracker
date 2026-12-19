# C-02: EtherHiding Python backdoor

**Cluster confidence:** medium · **CVE:** CVE-2026-142748 · **Last updated:** 2026-12-19

## Bottom line

Huntress observed one post-exploitation sequence on more than 100 hosts: encoded PowerShell used `IEX` to launch an embedded Python 3.11.7 interpreter from `%TEMP%\EdgeComponentStaging\`, which ran a randomly named script through `pythonw`. Huntress says the script is a backdoor that reads its C2 address from an Ethereum smart contract (EtherHiding) and persists through `%Startup%\MicrosoftEdgeUpdate.cmd`, a randomly named `<8hex>_svc.cmd` file and a scheduled task named `MicrosoftEdgeUpdateTask<4hex>`. We assess that these hosts probably (likely, 55–80%) ran one kit, because the staging folder and the three persistence names recur together. Huntress names no operator and publishes no smart-contract address, C2 or hash, so one operator is not shown; EtherHiding itself is a published technique, not an artifact of this kit.

- **Evidence base:** more than 100 affected hosts (Huntress counts hosts, not separate intrusions or organisations), one source
- **Defined by:** same kit
- **Main alternative:** several unrelated operators using Edge-themed names and the public EtherHiding technique. The same staging folder and the same three persistence names together make this unlikely. Whether one operator runs the kit is a separate, open question.

## Vendor names

_How each source names this activity._

| Source | Name or label used | Link |
| --- | --- | --- |
| Huntress | No name: an embedded Python backdoor using EtherHiding, launched from `EdgeComponentStaging` | [Huntress, Update #4](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Timeline (UTC)

_Dated events in time order._

| Time (UTC) | Event | Source | Observation |
| --- | --- | --- | --- |
| by 2026-12-10T14:30Z | Huntress reports the activity across more than 100 hosts (Update #4, 12/10 9:30am ET); activity dates are not given | Huntress | ✔ observed (victim telemetry) |

## Attack chain

_One row per step; legend: ✔ observed · ~ inferred · ↪ relayed · blank = not reported_

| Step | ATT&CK | Huntress |
| --- | --- | --- |
| NemesIIS exploitation of the IIS worker (Huntress reports the activity as NemesIIS post-exploitation) | T1190 Exploit Public-Facing Application | ✔ |
| Encoded PowerShell using `IEX` | T1059.001 PowerShell; T1027 Obfuscated Files or Information | ✔ |
| Embedded Python 3.11.7 interpreter launched from `%TEMP%\EdgeComponentStaging\`; `pythonw` runs a randomly named script | T1059.006 Python | ✔ |
| Backdoor reads its C2 address from an Ethereum smart contract (EtherHiding) | T1102.001 Dead Drop Resolver | ✔ |
| Persistence: `%Startup%\MicrosoftEdgeUpdate.cmd` and `<8hex>_svc.cmd` | T1547.001 Registry Run Keys / Startup Folder | ✔ |
| Persistence: scheduled task `MicrosoftEdgeUpdateTask<4hex>`, named like Microsoft Edge update tasks | T1053.005 Scheduled Task; T1036.004 Masquerade Task or Service | ✔ |
| C2 traffic and actions on objectives | | |

## Infrastructure

_Defanged indicators only._

None reported: Huntress publishes no smart-contract address, C2 address or hash for this activity.

## Indicators and detections

- [indicators.md](../indicators.md): 5 values carry C-02: `%TEMP%\EdgeComponentStaging\`, `%Startup%\MicrosoftEdgeUpdate.cmd`, `<8hex>_svc.cmd`, `MicrosoftEdgeUpdateTask<4hex>` and the folder name `EdgeComponentStaging` (Field Effect via Blackpoint Cyber, delivered by `1.ps1`; medium, with `ALSO-LINKED: C-15 low`). Sophos's Python second stage of `1.ps1` and its build ID, contract and wallet are [C-15](C-15-1ps1-python-loader.md) medium and carry `ALSO-LINKED: C-02 low` (Possibly related, below).
- [detections.md](../detections.md): [D-05](../detections.md#d-05-encoded-powershell-launches-an-embedded-python-from-edgecomponentstaging-etherhiding-backdoor).

## Discrepancies and variants

_Where sources disagree or differ._

None yet.

## Possibly related

_Low-confidence links that do not make the activity a member._

| Activity | Evidence | Confidence | Sources |
| --- | --- | --- | --- |
| Sophos's IOC CSV: a Python second stage (`e4df7b41…`) fetched by `1.ps1` from 45.86.68[.]64 ([C-15](C-15-1ps1-python-loader.md); formerly C-07), listed with a build ID, an Ethereum contract (`0xe2204a0869ace9db931fb79730ae9fa867a67de8`) and an ETH wallet | Python plus an Ethereum contract matches the technique Huntress describes, but Huntress publishes no contract, hash or delivery chain to compare, and EtherHiding is a published technique. Field Effect (Update 10) relays Blackpoint Cyber: `1.ps1` from 45.86.68[.]64 delivered XMRig and a Python backdoor staged in a folder named `EdgeComponentStaging`, with persistence disguised as Microsoft Edge update activity. That folder name is Huntress's C-02 artifact, a unique-artifact overlap, but it reaches us second-hand from a report we have not processed and with no hash or contract to compare; it stays low until Blackpoint's report is processed. A contract or hash match with Huntress's sample would make this a member | low | [Sophos](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) |
| Miner campaigns that persisted with "scheduled tasks disguised as Microsoft Edge updates" (Update #7) | Edge-themed scheduled tasks only; Huntress gives no task names, so they cannot be compared with `MicrosoftEdgeUpdateTask<4hex>` | low | [Huntress, Update #7](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) |

## Open questions and intelligence gaps

- **Infrastructure:** the smart-contract address, the chain and the C2 it returns are not reported by Huntress; Sophos's contract from the `1.ps1` second stage (Possibly related) is the only candidate. Any of them would allow network detection and an infrastructure overlap with other reporting.
- **Samples:** no hash of the script, the interpreter bundle or the persistence files is published.
- **Operator and scale:** the number of organisations, the activity dates and whether one operator runs the kit are not reported.
- **Delivery:** what the encoded PowerShell downloaded, and from where, is not reported.
- **Capabilities:** the backdoor's commands and any follow-on activity are not reported.

## Sources

- [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), Update #4 (2026-12-10), Update #7 (2026-12-11) and IOC table
- [Sophos: NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys), IOC CSV (2026-12-10), for the Possibly related second stage
- [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748), Update 10 (2026-12-14) and IOC table, relaying [Blackpoint Cyber](https://blackpointcyber.com/blog/nemesiis-exploitation-attempts-and-asp-net-machine-key-target/) (not processed) for the `1.ps1` link
