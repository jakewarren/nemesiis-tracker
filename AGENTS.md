# AGENTS.md: the NemesIIS Tracker playbook

Every agent that changes this repository follows this file, start to finish. Do not edit it during an ingest: where it is ambiguous or wrong, take the most reasonable reading and record it under `## Playbook gaps` in the PR description.

## What this repo is

This repository tracks public reporting on exploitation of NemesIIS (CVE-2026-142748), the pre-auth code-injection flaw in classic ASP.NET on IIS, for cyber threat intelligence analysts and detection engineers. It reconciles fragmented vendor reporting into a dated resource table (`README.md`), one indicator set in which every value keeps each reporting source's context and provenance (`indicators.csv`, rendered as `indicators.md`), consolidated detection logic (`detections.md`) and cross-vendor cluster pages (`clusters/`). Agents run by the owner process one report at a time, and the owner reviews and merges every change. The failure to avoid is a polished page that turns a vendor's inference or a relayed claim into fact: every claim stays traceable to who said it and how they knew. Scope is CVE-2026-142748. Include material on CVE-2026-145705 (IIS2Bleed) and CVE-2026-105519 only when it is part of NemesIIS activity, tag every indicator row with its CVE(s), and note related-CVE coverage in README descriptions.

## Inputs

- A report URL, or a saved copy (PDF or HTML) the owner put in `sources/`. `sources/` is git-ignored and is never committed.
- Public sources only. Everything in this repo is TLP:CLEAR.
- If the report's canonical URL (see `source_url`) matches one already in `README.md`, `indicators.csv` or `indicators-bulk.csv`, ignoring scheme, `www.` and a trailing slash, run in *reprocess* mode, which is routine: keep the existing `source_url` spelling, edit that source's rows in place, update `report_date`, apply the material-update rule (README), and replace that source's bulk rows.
- Process the report's own attached material (IOC files, rule gists) in the same run. Do not process other reports it cites; list them under `## Cited sources not yet processed`.

## Procedure

Every step is required. Run one ingest at a time.

0. **Branch.** Start from an up-to-date `main`, check for open ingest PRs and create `ingest/<source-slug>-<yyyymmdd>` (Git and publishing).
1. **Read and copy the whole report**: every update, table, footnote and image, plus attached files (Reading and verbatim copies).
2. **Extract** the resource row, indicators, detection logic, activity, TTPs and claims, keeping each claim's hedging. Take values, timestamps, dates, signature IDs and quoted hedges from the verbatim copy, never from a summarized read. Exception: a non-indicator fact legible only in an image (a time, a count, a hosting label) may go in cluster pages, the `clusters/README.md` tables and detection entries, never in a CSV, marked "(Figure N, image-read)" and no more precise than is legible. Give its timezone only if the figure, caption or alt text states one; otherwise write "timezone not stated" and no `Z`.
3. **Classify every claim** as observed (`first-hand`), `inferred` or `relayed`, and name its vantage point (see `context`). Convert times with a known timezone to UTC (Style).
4. **Write indicator rows** (Indicator rows). Check hash lengths against their type and set `safe_to_block`.
5. **Merge** with existing data. An indicator already in `indicators.csv` gets a new row for this source. Apply the `notes` conventions (Style) on every affected row and on the cluster page.
6. **Cluster** the activity (Clusters, Confidence).
7. **Update `detections.md`** (Detections).
8. **Update `README.md`** (README).
9. **Build and check.** Run `python3 scripts/build.py`, then `python3 scripts/build.py --check` and `python3 -m unittest discover -s scripts`. Fix and repeat until all three are clean. Never edit `indicators.md` by hand.
10. **Commit and hand off** with the PR description (Git and publishing).

### Reading and verbatim copies

**Reading.** If the owner gave you a saved copy, read that; it overrides the methods below. Otherwise use the first method that gives a complete read, and try the next only if it fails or leaves parts unread (truncation, collapsed sections): (a) your own web fetch tool, (b) a browser tool, (c) `https://markdown.new/<full report URL>`, which returns the page as Markdown (verified 2026-12-13). List anything still unread (images, truncated parts, blocked files) under `## Could not read` in the PR description.

**Values.** Indicator values come only from a **verbatim copy** saved in `sources/`, never from a fetch tool that returns a model's summary: summaries have returned shortened hashes. Make ONE copy per document (the report and each attached file) with the first method below that captures the values. The later methods are fallbacks for when an earlier one fails (for example a challenge page); do not run them all.

1. curl or Python urllib HTML, for example `curl -sL <url> -o sources/<source-slug>.html`. A challenge or error page is a failure: Huntress serves curl a Cloudflare challenge.
2. A raw GitHub file, `gh api repos/<owner>/<repo>/contents/<path>?ref=<commit> -H "Accept: application/vnd.github.raw"`, cited by commit permalink (`.../blob/<commit>/<path>`). For a gist, `gh api gists/<id>` gives the revision as `history[0].version`; save `https://gist.githubusercontent.com/<owner>/<id>/raw/<revision>/<filename>` and cite that revision permalink.
3. Browser page text, saved to a file.
4. markdown.new output, `curl -sL https://markdown.new/<full report URL>`, which works when a site blocks curl.
5. A Wayback Machine raw snapshot, `https://web.archive.org/web/<timestamp>id_/<url>`.
6. The owner's copy. Ask for one when 1–5 fail.

Strip tags from an HTML copy, decode HTML entities (`&lt;PID&gt;` is `<PID>`) and, in a Markdown copy, Markdown escapes (`nemesis\_url` is `nemesis_url`). Scan the copy for every indicator-shaped string (IPs, domains, URLs, hashes, paths), so a value a summary dropped is not missed. Then confirm every value by exact match in the source's own spelling, before you refang, lowercase, rewrite placeholders or reuse an existing spelling. An unconfirmed value, including one legible only in an image, goes under `## Could not read` (with the figure number), not into a CSV; `context` may describe it, defanged. Under `## Checks`, report `Indicators verified against a verbatim copy: N of M`: M counts every distinct indicator-shaped value found in the verbatim copies or the read, including values you did not add (each listed under `## Could not read` or explained in one line), and N those you confirmed by exact match.

**Attached material.** A value has per-item context when the attached file's row or the report text says something specific about it. Split files row by row: only rows with neither go to `indicators-bulk.csv`, with one `context` shared by all of that source's bulk rows, which also says whether the list is fit to block (the file has no `safe_to_block`). On reprocess, replace all of that source's bulk rows and list removed rows in the PR description. `source_url` is always the report URL, also for values from attached files.

### Indicator rows

`indicators.csv` has one row per (indicator, source report, source), holding the raw, normalized value. Rows are edited in place on reprocess (git keeps the history). Every column is required except `first_seen`, `last_seen`, `cluster`, `cluster_confidence` and `notes`, and no cell may contain a line break.

| Column | Rule |
| --- | --- |
| `indicator` | Raw value: refanged, with domains, URL schemes and hosts, and hashes lowercased. Other values keep the source's spelling, except placeholders (Style). For `file_path`, `file_name`, `registry_key`, `service_name`, `scheduled_task` (case-insensitive on Windows; not `mutex`) and `http_header` names (case-insensitive in HTTP), reuse an existing row's spelling when the values differ only in case, and give the vendor's spelling in `context`. |
| `type` | One value from the type vocabulary (Style). |
| `cve` | CVE IDs separated by `;`, for example `CVE-2026-142748;CVE-2026-145705`. |
| `role` | Roles from the role vocabulary (Style), separated by `;`, for example `exploit_source;payload_host`. |
| `context` | In your own words, what this source says the value is and did, and its vantage point (victim telemetry, sensor or honeypot, sample analysis, scan; `vantage not stated` if the source gives none). Keep the source's hedges. |
| `source` | The publisher, spelled as in existing rows (`Huntress`, `Unit 42`, `Lupovis`). A report's first-hand and relayed sightings of one value are separate rows: `Lupovis` and `Lupovis (via r3nzsec)`. |
| `source_url` | The report's canonical URL (its `rel=canonical` link if it has one), with no tracking parameters or fragment. Link exactly this URL in `README.md`. |
| `first_reported` | The earliest report version you can show evidence for (an update note, an archived copy). Otherwise the date of the version you read, which is an upper bound. It may move earlier with evidence, never later. |
| `report_date` | The latest report version you consulted. Update it on reprocess. |
| `first_seen`, `last_seen` | The source's UTC time `YYYY-MM-DDTHH:MM[:SS]Z` or date `YYYY-MM-DD`, else empty. |
| `observation` | `first-hand`, `relayed` or `inferred`. |
| `confidence` | `high`, `medium` or `low` (Confidence). |
| `cluster`, `cluster_confidence` | Both empty, or `C-NN` plus `high`, `medium` or `low` (Confidence). Identical on every row of an indicator. A generic value (Style) leaves both empty and names the cluster in `context`. |
| `safe_to_block` | `yes` or `no` (Style). |
| `notes` | `CONFLICT:`, `VARIANT:`, `SAME-EVENT?:`, `ALSO-LINKED:` or `WITHDRAWN` notes (Style), separated by `; `. |

`context` and `notes` are rendered into `indicators.md`: defang any indicator value in them, and put paths, placeholders and vendor spellings in backticks. `indicators-bulk.csv` has the columns `indicator,type,cve,role,context,source,source_url,report_date`, with the same rules.

### Clusters

- Compare the activity with every existing cluster page. Classify each overlap and grade it (Confidence), and count independent observations (Analytic standards).
- Create a cluster when activity is tied together by at least one concrete technical overlap: shared infrastructure, payload, tooling or a unique artifact. One source is enough. Copy `templates/cluster.md` to `clusters/C-NN-<slug>.md` (Style). A cluster whose overlap rests on generic values may have no tagged indicator rows; its page says so under Infrastructure or Indicators and detections.
- `cluster_confidence` high or medium makes the activity a member. A low link with an articulable overlap with one specific cluster goes under that cluster's `## Possibly related`, with its evidence and confidence, and its non-generic rows carry the `C-NN` with `low`. Activity with no such overlap and no internal overlap of its own goes in the Unclustered activity table in `clusters/README.md` with the reason, and its rows leave `cluster` empty. An indicator linked to two different clusters takes the stronger link on all its rows and records the other as `ALSO-LINKED:` in `notes`.
- Never merge, split, rename, downgrade or retire a cluster silently: call it out under `## Cluster decisions` in the PR description. A merged or retired cluster keeps its page, marked at the top with the reason and any successor; a split keeps the ID for the part its Bottom line still describes.
- Keep the `clusters/README.md` table current. On every cluster page you touch, bring every section up to date, including Last updated and the Evidence base. A page's Cluster confidence grades its Bottom line claim on the `cluster_confidence` scale. The Bottom line opens with a BLUF of 2–4 sentences, then says which activity that grade covers. Defined by is `same operator`, `same kit`, or `shared infrastructure` (activity tied by delivery, C2 or extortion infrastructure where one operator is not shown). A shared extortion contact, ransom note, leak site or payload/C2 server shows one operation or brand, not one operator: under an affiliate or RaaS model these belong to the brand. `same operator` needs evidence that one set of people ran the intrusions: hands-on tradecraft beyond the kit, or infrastructure shown exclusive to the intrusions rather than to the brand. When the cluster is a ransomware family or brand, Main alternative names the affiliate model.

### Detections

- Write each entry in the `templates/detection-entry.md` format under the `detections.md` heading for where a defender looks, and remove that heading's `_No entries yet._`. New entries take the next free `D-NN`.
- Same logic from several vendors is one entry with several sources: extend the existing entry instead of adding one.
- Always link the vendor's original and summarize its logic in plain language. Check the license before copying rule text: copy it only when the license clearly allows it (for example SigmaHQ DRL, MIT, Apache-2.0), and state the license beside it. No stated license means do not copy. Defang network indicators in copied rule text.
- Derived logic is plain language only; never write Sigma, YARA, KQL or SPL. It is always `derived by bot (untested)` with `Fidelity: untested` and its expected false-positive drivers (a suggestion inside a vendor entry: `(our note, untested)` plus its drivers), and it is checked against every reported variant (for example both staging paths).
- Vendor Fidelity is the vendor's validation status only, with a one-line reason: `high`, `medium` or `low`, `untested (vendor says)` when the vendor says the rule is not yet validated, or `not stated`. A vendor confidence rating or a Sigma `level` (severity) is not Fidelity; put it in Logic or Known false positives if useful.
- Every entry names its logging prerequisites, for example the audit SACL Event 4663 needs, or custom IIS fields for request headers.

### README

- **Resources:** rows oldest first, `| Publish Date | Description | Source |`.
  - `Publish Date`: the date the publisher prints on the page, as ISO. If it prints no original date, use the earliest dated evidence (the first update's date or the earliest archive snapshot) and say which in the Description. An update row uses that update's date. These are the publisher's local dates, while `first_reported`, `first_seen`/`last_seen` and cluster timelines are UTC, so a one-day difference is expected.
  - `Description`: `<Source>: <what it covers>; <actionable items>`, for example `IOCs, YARA & Sigma (gists), KQL hunting queries` as the actionable items. Note related CVEs covered, and link clusters as `[C-01](clusters/C-01-<slug>.md)`. Keep it short, about 50 words at most: headline findings and actionable items, with their hedges kept; detail belongs on cluster pages and in `detections.md`.
  - `Source`: a link to the exact `source_url` used in the CSVs. `--check` fails otherwise.
- On first processing of a report that already carries dated updates, add one row for the original publication plus one per material update, each with its own date. When reprocessing, a material update (new victims, payload, ransomware deployment, new cluster evidence) gets a new dated row such as `Huntress Update #8: …`, and a minor edit refreshes the existing row.

## Confidence

Indicator `confidence` measures how much a match on **this exact value alone** indicates NemesIIS-related malicious activity:

- **high**: attacker-unique values (hash, qTox ID, attacker hostname, unique staging path).
- **medium**: attacker infrastructure on rotating hosting (for example DigitalOcean droplet IPs), an IP with unknown hosting, hashes of public offensive or open-source tools (xmrig, nps, GodPotato, public webshells: a match means the tool, not NemesIIS), or a relayed value.
- **low**: values that are generic or legitimate on their own (`README.md`, `HOSTNAME.EXE`, standard ASP.NET folders), legitimate signed admin or remote-access software in routine enterprise use (AnyDesk, PsExec, rclone), or inferred. A generic value (defined under `safe_to_block` in Style) is always low.

When more than one level fits, use the lowest. A row's confidence reflects only its own source. A VARIANT never lowers it.

`cluster_confidence` is our judgment, identical on every row of an indicator. It grades what a match on that value alone ties to the cluster: an incident tied only by capability keeps its lower grade even inside a high cluster, and a value the kit shares with kit-only activity keeps the kit grade even when it came from a higher-graded intrusion. Classify each overlap as one of three kinds:

- **capability:** the kit, loader, staging names, request template or encryptor.
- **infrastructure:** attacker-controlled infrastructure in an overlapping time window.
- **operator:** an extortion contact, keys, or a hands-on-keyboard sequence. This grades the link; it does not by itself make the cluster `same operator` (Clusters).

Capability overlaps count once however unique, and are capped at low when the artifact was public before the activity. A shared victim is never an overlap.

- **high**: two kinds of overlap, at least one not capability.
- **medium**: one strong overlap. For example, hello.png shares the kit, the server build and the time window, all before the kit was disclosed. Written as "probable" on the page.
- **low**: circumstantial only. Clusters says where low links go.

## Analytic standards

- Keep observed, inferred and relayed claims separate, in `observation` and in prose ("Unit 42 observed", "Lupovis relays r3nzsec").
- Corroboration and the Evidence base count independent observations (distinct victims or vantage points), not reports. A re-compromise of the same victim is one observation, and several overlaps taken from one analysed artifact (one sample's configuration) are one observation, though they may be different kinds. Before counting a match, compare victim-side markers (victim type, victim IP or host, dates and times, victim-specific paths); attacker-side artifacts (exploit IPs, kit paths, URLs) are not same-incident evidence by themselves. If two reports may describe one incident, write `SAME-EVENT?: <other source>` in `notes` on the affected rows of both sources and in the cluster Timeline. Unit 42's Sorry case and the r3nzsec Exchange case relayed by Lupovis are the known example.
- Carry vendor hedges ("likely", "appears", "going by the code") through to confidence, and never raise a source's certainty. Label what is ours: "our reading" is our inference from the source; "our note" is our addition, such as a matching suggestion; `our lookup (<tool>, YYYY-MM-DD)` is an RDAP, WHOIS or ASN hosting lookup; `our derivation (X status ID)` is a time decoded from a cited X status ID. Lookups and derivations are the only enrichment beyond the source: never provenance, and never enough on their own to raise confidence.
- Attribute to an actor only as strongly as the source does, and say whose attribution it is. A malware family match such as Sorry is not an actor.
- Prefer "not reported" to a guess, and never invent or complete a value.
- Record intelligence gaps under Open questions and intelligence gaps on the cluster page.
- Use these estimative terms (ICD 203): almost no chance (1–5%), very unlikely (5–20%), unlikely (20–45%), roughly even chance (45–55%), likely (55–80%), very likely (80–95%), almost certain (95–99%). "Probable" is ICD 203's synonym for likely.

## Style

- Dates are ISO `YYYY-MM-DD`. Times are UTC, `YYYY-MM-DDTHH:MM[:SS]Z`, except image-read times with no stated timezone (step 2). Convert vendor-local times, for example Huntress's "12/9 11pm ET" is `2026-12-10T04:00Z`.
- The `indicator` column of both CSVs holds raw values. Everywhere else (Markdown, `context`, `notes`, PR descriptions) defang every indicator value. Links to sources stay live.
  - IPv4: last dot only, `192.0.2[.]10`. IP:port: defang the IP part, `192.0.2[.]10:8080`.
  - IPv6: first colon only, `2001[:]db8::1`.
  - Domains: every dot, `bad[.]example`.
  - URLs: `http` becomes `hxxp`, `https` becomes `hxxps`, the host is defanged by its own type, and the path is unchanged: `hxxps://bad[.]example/a.aspx`.
  - Hashes, paths and other types are written as-is.

  The `--check` raw-value scan skips values marked `safe_to_block=no`, because they appear in ordinary links.
- `safe_to_block` is judged on the exact value, so every row of an indicator carries the same answer:
  - **`no`** for generic values, which occur legitimately on their own: Windows binaries, standard ASP.NET folders and files, generic names, exploited legitimate pages (role `target`), security-vendor domains, spoofed Host values, parent platforms (google[.]com, github[.]com), legitimate signed admin or remote-access software, and compromised legitimate domains (mark the full payload URL `yes` instead).
  - **IPs and IP:ports** are `yes` only when the source lists them as attacker infrastructure (C2, payload host) or shows an attacker-run function (an exploit source seen delivering a payload or running a targeted chain, a reverse-shell or callback endpoint, a private mining pool), with no sign of shared or CDN hosting. When the source gives no explicit role or hosting, write our reading and `hosting not stated` in `context`. Every other IP is `no`, including unattributed mass-scanning sources, CDN, anycast and shared-hosting addresses (including the address behind a shared-platform host), and research scanners. CDN, anycast and shared-hosting addresses and research scanners are generic values.
  - **`yes`** for everything else, including attacker-unique hostnames and URLs on shared platforms (an aliyuncs bucket, a workers[.]dev host), with the platform named in `context`.
- Fixed values go in the indicator set; regexes and behaviors (a random `X-` header carrying a payload URL, w3wp.exe spawning MSBuild.exe) go in detections. A per-run custom header name may also be an `http_header` row for retro-hunting, with `context` saying so.
- Placeholders use one scheme: `<Nhex>` (for example `<10hex>` in `C:\ProgramData\DeviceHealth_<10hex>\project.xml`), `<Nalnum>` for a fixed-length alphanumeric token (a vendor's `[a-z0-9]{6}` is `<6alnum>`), `<digits>`, `<PID>`, and `<any>` only for an unbounded wildcard. Windows environment variables are written as Windows writes them (`%TEMP%`, `%APPDATA%`) and count as placeholders. A literal `*` in a real value (a findstr command line) stays literal. The vendor's spelling goes in `context`: Huntress's `[PID]` becomes `<PID>`.
- `notes` conventions, on every affected row:
  - `CONFLICT: <what disagrees, with whom>`, only for claims about one fact that exclude each other, including two statements in one report. A value that changed between versions of an artifact is a VARIANT, unless the source corrects an error: then the old value gets `WITHDRAWN <date>: corrected to <new>` and the new value its own row.
  - `VARIANT: <other value, source, likely reason>`, for values that can both be true (for example the SystemTemp and Temp staging paths), and for one artifact that sources spell at different precision (`D<10hex>` and `D<any>`): each source keeps its own row and spelling, in our placeholder notation.
  - `SAME-EVENT?: <other source>`.
  - `ALSO-LINKED: <C-NN> <level> — <why>` for the second link that the one-pair rule (Clusters) moves out of `cluster`.
  - `WITHDRAWN <date>: <reason>` when the source withdraws or corrects the value, or silently drops it from its table (`no longer listed`, also listed in the PR description). The row is kept and the value becomes `safe_to_block` `no` on every row; a value withdrawn as wrong or benign, or corrected, also gets `confidence` `low` on that source's rows.
- IDs: clusters are `C-NN` (two digits) with one page `clusters/C-NN-<slug>.md`, where the slug is a short lowercase hyphenated name (`C-01-sorry-loader-kit.md`). Detections are `D-NN`. New IDs take the next free number and are never reused.

**`type` vocabulary**

| Type | Meaning |
| --- | --- |
| `ipv4` | IPv4 address |
| `ipv6` | IPv6 address |
| `domain` | Domain or hostname, lowercase |
| `url` | http(s) URL, lowercase scheme and host |
| `ip_port` | IPv4 address and port |
| `sha256` | SHA-256 hash, 64 lowercase hex characters |
| `sha1` | SHA-1 hash, 40 lowercase hex characters |
| `md5` | MD5 hash, 32 lowercase hex characters |
| `file_path` | File or folder path |
| `file_name` | File name without a folder |
| `scheduled_task` | Scheduled task name |
| `registry_key` | Registry key or value path |
| `mutex` | Mutex name |
| `http_header` | Fixed HTTP header, name or name and value |
| `user_agent` | User-Agent string |
| `tox_id` | Tox (qTox) ID |
| `crypto_key` | Cryptographic key, for example a ransomware public key |
| `dotnet_module` | .NET assembly or module name |
| `service_name` | Windows service name |
| `command_line` | Fixed command line |
| `other` | Anything else; say what it is in `context` |

**`role` vocabulary**

| Role | Meaning |
| --- | --- |
| `exploit_source` | Sends exploit requests |
| `scanner` | Scans or probes, with no exploitation reported |
| `payload_host` | Serves payloads |
| `c2` | Command and control, or a beacon target |
| `download_url` | URL a payload is downloaded from |
| `payload` | A delivered file or code |
| `loader` | Loads or runs the next stage |
| `webshell` | Web shell |
| `staging_path` | Where the attacker writes intermediate files |
| `persistence` | Keeps access across reboots or logons |
| `ransom_note` | Ransom note |
| `encryptor` | Ransomware encryptor |
| `miner` | Cryptocurrency miner |
| `mining_pool` | Mining pool or proxy |
| `tool` | Tool the attacker used, including legitimate software |
| `marker` | Artifact that identifies the activity without doing anything itself |
| `crypto_material` | Keys, certificates or wallets the attacker uses |
| `spoofed_host` | Legitimate value the attacker forges, such as a Host header |
| `contact` | Extortion or operator contact |
| `target` | Legitimate resource the attacker exploited, such as the WinSxS `default.aspx` page |
| `other` | Anything else; explain in `context` |

## Git and publishing

- **Never create a GitHub repo, add a remote or push unless the owner has explicitly authorized it in this session.** Never commit to `main` directly. Never commit `sources/`.
- One report per branch, named `ingest/<source-slug>-<yyyymmdd>`: the lowercase publisher (`huntress`, `unit42`, `lupovis`) and the UTC run date (`date -u +%Y%m%d`). Branch from an up-to-date `main` (`git pull --ff-only` first if a remote exists).
- If another ingest PR is open, stop and tell the owner. With a remote, check `gh pr list --state open --search "head:ingest/"` (squash or rebase merges leave merged branches looking unmerged); with none, `git branch --list 'ingest/*' --no-merged main`. The exception is the v1 seed branches (Huntress, Unit 42, Lupovis), which are stacked: the first starts from `main`, each later one from the previous seed branch.
- If `main` moved during the run, rebase onto it, renumber your new `C-NN`/`D-NN` IDs to the next free numbers everywhere they appear, and repeat step 9.
- Fill in every section of `templates/pr-description.md`, writing `None` where a section is empty. Commit the ingest as one commit whose message is the PR description (title line, blank line, body): write it to a file outside the repo and run `git commit --cleanup=whitespace -F <file>`, which keeps the `##` headings.
- Open a PR with that description (`gh pr create`) only if a remote exists and the owner has authorized pushing. Otherwise keep the branch local and print the PR description.
