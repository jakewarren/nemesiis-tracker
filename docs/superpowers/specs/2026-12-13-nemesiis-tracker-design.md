# NemesIIS Tracker — Design

Date: 2026-12-13
Status: approved (2026-12-13)

> **AGENTS.md is authoritative where this design and AGENTS.md differ.** This document
> records the design as approved; the playbook has moved on since, through the owner's
> decisions and review findings.
>
> **Deviations since approval** (where AGENTS.md now has the rule):
> - §6.3 placeholders: `<Nhex>`, `<Nalnum>`, `<digits>`, `<PID>`, `<any>` and `%VAR%`; a literal `*` stays literal (Style).
> - §6.3 confidence: public offensive-tool hashes and IPs of unknown hosting are medium, dual-use admin software and every generic value low, and the lowest fitting level wins (Confidence).
> - §6.3 safe_to_block: one answer per value on every row; IPs only for attacker infrastructure or an attacker-run function; CDN, anycast and shared hosting are generic; a `WITHDRAWN` value is `no` (Style).
> - §6.3 cluster grading: `cluster_confidence` grades what a match on the value alone ties to the cluster; generic values carry no tag; a second cluster goes in `ALSO-LINKED:` (Clusters, Confidence).
> - §6.3 notes: `ALSO-LINKED:`; `VARIANT:` also covers one artifact spelt at different precision; corrections and silent drops are `WITHDRAWN` (Style).
> - §6.4 bulk lists: the shared `context` also says whether the list is fit to block (Reading and verbatim copies).
> - §6.6 Fidelity: adds `untested (vendor says)` and `not stated`; a vendor rating or Sigma `level` is not Fidelity; derived suggestions inside vendor entries are `(our note, untested)` (Detections).
> - §6.7 Defined by: adds `shared infrastructure`; a shared contact or server shows one operation or brand, not one operator; the Bottom line opens with a 2–4 sentence BLUF, then the scope of the grade (Clusters).
> - §6.7 counting: victim-side, not attacker-side, markers decide a same incident; a re-compromise or one analysed artifact counts once (Analytic standards).
> - Enrichment, not in this design: RDAP, WHOIS or ASN lookups and times decoded from X status IDs, labelled and never provenance (Analytic standards).
> - Image-read facts, not in this design: allowed outside the CSVs, marked "(Figure N, image-read)" (Procedure step 2).
> - §4 and §6.8 reading and verbatim copies: gist revision permalinks, Wayback raw snapshots, decoding rules and the `N of M` count (Reading and verbatim copies).
> - §6.8 procedure: the branch is created first (step 0); step 9 also runs the unit tests (Procedure).
> - §6.9 raw-value scan: skips values marked `safe_to_block=no`, `docs/`, `sources/` and top-level dot directories (Style).
> - §6.9 checks added: whitespace or invisible characters in values, `safe_to_block` disagreement, `WITHDRAWN` on a blockable row, `first_seen` after `last_seen`, unreadable CSVs (`scripts/build.py`).
> - §6.10 and §7: the build is on branch `2026-12-13-nemesiis-tracker`, which the owner fast-forwards to `main` (Git and publishing).

## 1. Intent

A public GitHub repository that gives defenders one place to track exploitation of
**NemesIIS (CVE-2026-142748)**, the pre-auth code-injection flaw in classic ASP.NET on
IIS. It is modeled on curated-intel's
[MOVEit-Transfer tracker](https://github.com/curated-intel/MOVEit-Transfer), which is a
single README table of dated resources, but goes further. It adds a consolidated
indicator set where every indicator carries context and provenance, one page for every
known or derived detection, and per-cluster pages that set vendors' reporting side by
side.

**Readers:** cyber threat intelligence analysts and detection engineers.

**Maintainers:** AI agents (Claude Code, Grok and others) run by the owner. The owner
hands an agent a vendor report URL. The agent processes it the way a top 1% intel
analyst would and opens a pull request. The owner reviews and merges every PR.

**Why it is needed:** the vendor reporting is fragmented and inconsistent. In the first
three reports:

- The same IP (198.211.104[.]54) appears in all three, each describing a different
  part of its role: exploit source and payload host (Unit 42, Lupovis) and the
  ransomware DLL's beacon target (Huntress).
- No vendor names the clusters. Huntress says outright that it does not attribute the
  activity. Unit 42 leaves its post-exploitation clusters unnamed. "Sorry" is a
  ransomware family match, not an actor.
- Vendors report details that differ. Some are variants that can both be true: the
  staging path is `C:\Windows\SystemTemp\nemesis_url\main_<PID>.txt` per Unit 42 (an
  Exchange server) but `C:\Windows\Temp\nemesis_url-main_[PID].txt` per Huntress
  (Server 2012 R2, which has no SystemTemp). Some are real conflicts: Huntress gives
  both Dec 8 and Dec 9 as first exploitation.
- Reports can describe the same incident. Unit 42's Sorry case and the r3nzsec
  Exchange case that Lupovis relays share the date, exploit source and payload, so
  counting reports would double-count one intrusion.
- Reports change after publication. Huntress is on Update #8, Unit 42 has been updated
  twice, and Lupovis says it will update.
- Some reports pass on others' findings. Lupovis relays r3nzsec's public Exchange case,
  including IPs it says it never saw itself.

A defender needs this reconciled, with every claim traceable to who said it and how
they knew.

## 2. Goals, non-goals, anti-goals

### Goals
1. A dated **master resource table** in README.md, in MOVEit style. Each description
   names everything actionable in the resource (for example "IOCs, YARA & Sigma
   (gists), Event 4663 hunting logic"). There is no separate Actionable column.
2. A **consolidated indicator set** in CSV (raw values) and Markdown (defanged). Every
   indicator has a context comment and provenance for each source that reports it.
3. A **detections page** that consolidates vendor-published and bot-derived detection
   logic.
4. **Cluster pages** with cross-vendor analysis, one per campaign or cluster. The first
   is C-01, the Sorry ransomware loader kit.
5. A single **agent playbook** (AGENTS.md) that any agent follows to process a report to
   a high analytic standard.
6. **Automated checks** that catch format and consistency errors before the owner
   reviews a PR.

### Non-goals (v1)
- Rule files (Sigma, YARA, KQL, SPL) written by bots. Derived detections are
  plain-language logic only.
- Triggering agents from GitHub issues or Actions. Agents are run locally, and an issue
  trigger can be added later without rework.
- Automatic discovery or monitoring of new reports. The owner chooses what to process.
- STIX, MISP or TIP feed exports.
- A Diamond Model summary diagram (the MOVEit repo has one as an image).
- Our own actor attribution beyond what sources state.
- Treating CVE-2026-145705 (IIS2Bleed) and CVE-2026-105519 as equal subjects. They are
  in scope only when part of NemesIIS activity (see §4).

### Anti-goals (failure even if it technically works)
- A polished tracker that turns vendor inferences or relayed claims into facts.
- An indicator with no traceable source, or whose context has been flattened across
  vendors.
- A blocklist that breaks things, such as blocking google.com because it appears as a
  spoofed Host header.
- Detection entries that look deployable but have never been tested, without saying so.
- Bot content going live without human review.
- Reproducing vendor rule text whose license does not allow it.

## 3. Constraints
- **Several different agents.** Every process rule lives in AGENTS.md. CLAUDE.md
  contains only a pointer to AGENTS.md. Tooling must need nothing beyond git, `gh`, and
  Python 3 standard library.
- **Agents cannot always read everything.** In testing, the fetcher could not read
  indicators shown in images, capped verbatim quotes on non-preapproved sites (so full
  KQL and XQL could not be copied), and needed several passes for a 115k-character page.
  The playbook must make the agent list what it could not read, and must accept a saved
  copy (PDF or HTML) from the owner as input. Fetch tools that return a model's summary
  can also alter values (in review, hashes came back shortened), so every indicator
  value must be confirmed against a verbatim copy. Huntress blocks curl with a
  Cloudflare challenge, while `https://markdown.new/<full URL>` returned it verbatim.
- **Public repo, published only on the owner's say-so.** Content is TLP:CLEAR and
  public sources only. Nobody creates the GitHub repo, adds a remote or pushes until
  the owner explicitly authorizes it. Until then, everything is built and committed
  locally.
- **Copyright and licensing.** Summarize vendor content in our own words. Copy rule text
  in full only when its license clearly allows it.
- **Reports change.** Reprocessing a known URL is a normal operation, not an error.

## 4. Decisions made with the owner

| Topic | Decision |
|---|---|
| Review | Every bot change goes in a PR, and the owner merges it. Nothing is committed directly to main. |
| CVE scope | Track CVE-2026-142748. Include material on CVE-2026-145705 and CVE-2026-105519 only when it is part of NemesIIS activity. Tag every indicator row with its CVE(s). Note related-CVE coverage in README descriptions. |
| Clustering | Link activity to clusters with **graded confidence**. Every link states its evidence and confidence. Weaker links appear as "Possibly related" with evidence rather than being left out. Example: Lupovis's hello.png runs use the same 57-request kit as the Sorry data.js runs but deliver an unknown payload, so they appear on C-01 as a probable link. |
| Bulk indicators | Rows with no per-item context (for example a bare list of scanner IPs) go in a **separate `indicators-bulk.csv`** with one shared comment per source. Mixed files are split row by row: most of Huntress's IOC CSV has per-row context, and those rows go in the main set. |
| Fetch order | The agent's web fetch tool, then a browser tool, then https://markdown.new. List gaps only if all fail. |
| Indicator values | Every value must exact-match a verbatim copy of the source, never a model's summary. |
| Analyst review | All 10 findings of the 2026-12-13 senior CTI review were accepted. They are reflected in §6.3–§6.10. |
| Defanging | `indicators.csv` holds raw values. All Markdown is defanged. |
| Actionable | No column. The README description names everything actionable, as MOVEit does. |
| Derived detections | **Plain-language logic only**, with no rule files. |
| Vendor detections | Always link to the original and summarize its logic in plain language. Copy the rule text in full only when the license clearly allows it (for example SigmaHQ DRL, or MIT/Apache repos), and record that license. |
| Report updates | A material update (new victims, payload, ransomware deployment, new cluster evidence) gets a **new dated README row**. Minor edits refresh the existing row. |
| Running agents | Run locally: "process <url>" in a clone. AGENTS.md is the playbook, and CLAUDE.md links to it. |
| Cited sources | Process the source's own attached material (IOC CSVs, rule gists) in the same run. List other cited reports in the PR description as "not yet processed". |
| v1 content | Skeleton plus the three seed reports processed through the playbook. |
| Sync approach | Approach B (see §5). |

## 5. Approaches considered

**A. Everything hand-edited, plus a checker.** Bots edit every file directly, and a
script flags mismatches between the CSV and the Markdown. This has the least machinery
and is closest to MOVEit. However, every indicator is written twice, and grouping
several sources under one indicator by hand is error-prone for bots. A checker can
catch drift but cannot fix it.

**B. CSV is the master for indicators; the Markdown indicators page is generated.
(Chosen.)** Bots only add rows to `indicators.csv`. One standard-library Python script
generates `indicators.md` and runs every check. Judgment content (README table,
detections, cluster pages) stays hand-written. Drift is impossible where there is the
most data, and only one short script needs maintaining.

**C. One YAML file per report, with every page generated.** This gives the strictest
provenance, and an updated report shows up as a clean diff. It is also the heaviest
option: a schema, a generator for every page, and bots writing structured data instead
of prose. The cluster analysis would still be hand-written, so it gains little over B.

The owner chose B.

## 6. The design

### 6.1 Repository layout

```
README.md               Master resource table (hand-edited)
AGENTS.md               The playbook every agent follows
CLAUDE.md               One line: follow AGENTS.md
indicators.csv          Master copy: one row per indicator per source report, raw values
indicators.md           GENERATED from indicators.csv — grouped by indicator, defanged
indicators-bulk.csv     Bulk lists, one shared comment per source
detections.md           Detection entries (hand-edited)
clusters/
  README.md             Cluster index + "Unclustered activity"
  C-01-<slug>.md        One page per cluster
templates/
  cluster.md            Cluster page template
  detection-entry.md    Detection entry template
  pr-description.md     PR description template
scripts/
  build.py              Generates indicators.md; --check runs all checks
  test_build.py         Small tests for build.py
.github/workflows/check.yml   Runs `python3 scripts/build.py --check` on every PR
.gitignore              Ignores sources/ (saved report copies)
LICENSE
```

### 6.2 README.md
Owner change 2026-12-13: At a glance and the Type column removed.

1. Title and one-line purpose, with links to indicators, detections and clusters.
2. **Master resource table** with three columns:
   `Publish Date | Description | Source`.
   - The description names actionable content and the related CVEs covered, and links
     clusters as `[C-01](clusters/C-01-...)`.
   - Rows are in chronological order. Material updates get their own row, for example
     `Huntress Update #8: …`.

### 6.3 indicators.csv (master copy)
One row per **(indicator, source report, source)**, so a report's first-hand and
relayed sightings of the same value are separate rows (for example `Lupovis` and
`Lupovis (via r3nzsec)`). When a report is updated, its existing rows are edited in
place (git keeps the history) and `report_date` is updated.

| Column | Content |
|---|---|
| `indicator` | Raw value, normalized (lowercase domains, refanged) |
| `type` | Controlled vocabulary: ipv4, ipv6, domain, url, ip_port, sha256, sha1, md5, file_path, file_name, scheduled_task, registry_key, mutex, http_header, user_agent, tox_id, crypto_key, dotnet_module, service_name, command_line, other |
| `cve` | Semicolon-separated, e.g. `CVE-2026-142748` |
| `role` | Semicolon-separated, from a controlled vocabulary listed in AGENTS.md (exploit_source, payload_host, c2, download_url, payload, webshell, staging_path, persistence, ransom_note, tool, mining_pool, spoofed_host, contact, target, …). Several roles are allowed, e.g. `exploit_source;payload_host`. `target` marks a legitimate resource the attacker exploited, such as the WinSxS `default.aspx` page. |
| `context` | Analyst comment: what this source says the indicator is and did, in our words |
| `source` | Publisher, plus original reporter when relayed, e.g. `Lupovis (via r3nzsec)` |
| `source_url` | URL of the report |
| `first_reported` | ISO date of the earliest report version you can show the source published the indicator in. If you cannot tell, use the date of the version you read, which is an upper bound. It may move earlier with evidence, never later. |
| `report_date` | ISO date of the latest report version consulted |
| `first_seen` / `last_seen` | ISO UTC timestamp or date if the source gives one, else empty |
| `observation` | `first-hand` (the source saw it), `relayed` (the source passes on someone else's finding) or `inferred` (the source's own inference, e.g. "going by the code"). `context` names the vantage point: victim telemetry, sensor or honeypot, sample analysis, or scan. |
| `confidence` | high / medium / low that a match on **this exact value alone** indicates NemesIIS-related malicious activity. **high:** attacker-unique values (hash, qTox ID, attacker hostname, unique staging path). **medium:** attacker infrastructure on rotating hosting (for example DigitalOcean droplet IPs), or relayed values. **low:** values that are generic or legitimate on their own, or inferred. |
| `cluster` | Our judgment, not the source's: e.g. `C-01`, or empty. Every row of the same indicator must agree. |
| `cluster_confidence` | Our judgment: high / medium / low, or empty. It must agree across an indicator's rows. high and medium mean member; low means Possibly related only. |
| `safe_to_block` | `yes` / `no`, judged on the exact value. **`no`** when the value occurs legitimately on its own: Windows binaries, standard ASP.NET folders and files, generic names, exploited legitimate pages, security-vendor domains, spoofed Host values and parent platforms (google.com, github.com). **`yes`** for attacker-unique hostnames and URLs on shared platforms (an aliyuncs bucket, a workers.dev host), with the platform named in `context`. |
| `notes` | Optional. **`CONFLICT: …`** only for claims about one fact that exclude each other. **`VARIANT: <other value, source, likely reason>`** for values that can both be true; confidence is unchanged. **`SAME-EVENT?: <other source>`** when two reports may describe one incident. **`WITHDRAWN <date>: …`** when the source withdraws the value; the row is kept. |

Fixed values go in the indicator set. Placeholder paths such as
`C:\ProgramData\DeviceHealth_<10hex>\project.xml` are patterns, kept in the indicator
set so that vendors' sightings group together. They use one notation (`<10hex>`,
`<6hex>`, `<PID>`, `*`), keep the vendor's own spelling in `context`, and are marked
"pattern, not a literal value" in `indicators.md`. Regexes and behavior patterns go on
the detections page. Examples are a random custom `X-` request header carrying a
payload URL (case varies: `X-ATOUXL`, `X-Ejqtgq`) and w3wp.exe spawning MSBuild.exe.
A per-run custom header name may also be an `http_header` row for retro-hunting, with
`context` saying so.

### 6.4 indicators-bulk.csv
Columns: `indicator,type,cve,role,context,source,source_url,report_date`. `context` is
one comment shared by all rows from that source. Only rows with no per-item context
belong here. When a bulk source is reprocessed, all of that source's rows are replaced,
and the PR lists any rows removed. This file is not rendered in Markdown.
`indicators.md` links to it and shows row counts per source.

### 6.5 indicators.md (generated, never hand-edited)
- A banner saying the page is generated, and from what.
- Counts by type and cluster, and a link to the bulk file with counts per source.
- Sections by type. Within each, one entry per indicator: the defanged value, type,
  clusters with confidence, and a ⚠ "do not block" marker if any row says
  `safe_to_block=no`. Under the entry is one bullet per source with date, role,
  context, observation, confidence and a link. Notes (CONFLICT, VARIANT, SAME-EVENT?,
  WITHDRAWN) are rendered visibly. Values containing a placeholder are marked
  "pattern, not a literal value".

Defanging: IPs `1.2.3[.]4`, IP:port `1.2.3[.]4:443`, domains `example[.]com`, URLs `hxxp(s)://…` plus dot
defang. Hashes, paths and other types are shown as-is.

### 6.6 detections.md
Sections by where a defender looks: **IIS / web logs**, **Process (EDR / Sysmon)**,
**File**, **Network**, **Windows Security events (e.g. 4663)**, **Registry**, plus
**Vendor product coverage** (for example Palo Alto signatures 97885/98005, Cortex XDR
content update). Each entry follows `templates/detection-entry.md`:

- `D-NN` ID and title
- **Origin:** `vendor-published rule` | `vendor-described logic` | `derived by bot (untested)`
- **Sources:** each source that publishes or describes it, with links
- **Rule text:** a link to the original, or copied inline only if licensed (license stated)
- **Log source, fields and prerequisites**, for example the audit SACL that Event 4663
  needs, or the custom IIS logging fields needed to see request headers
- **Logic:** plain language
- **Fidelity:** high / medium / low with a one-line reason, as the vendor validated it.
  Derived entries are `untested`, with the expected false-positive drivers.
- **Known false positives**, for example that vbc.exe under w3wp.exe is normal page
  compilation
- **Gaps and evasions**
- **Clusters**, **CVE**

When several vendors describe the same logic, it becomes one entry with several sources.
Derived logic is checked against every reported variant.

### 6.7 Cluster pages
Neutral IDs `C-NN` plus a plain slug, for example
`C-01-sorry-loader-kit.md`. Sections, from `templates/cluster.md`:

1. **Bottom line.** Two to four sentences, plus cluster confidence. Under it:
   - **Evidence base:** N independent observations.
   - **Defined by:** same operator, or same kit.
   - **Main alternative:** for example, "a shared kit, with Sorry deployed by one of
     several kit users".
2. **Vendor names.** What each source calls this activity.
3. **Timeline.** Cross-vendor, UTC, each event sourced.
4. **Attack chain.** Steps mapped to ATT&CK, with a column per source showing who
   observed what.
5. **Infrastructure.**
6. **Indicators and detections.** Links into indicators.md and detections.md, with key
   items summarized.
7. **Discrepancies and variants.** Where sources disagree (CONFLICT) or report values
   that can both be true (VARIANT), and what each says.
8. **Possibly related.** Activity with weaker links, each with its evidence and
   confidence.
9. **Open questions and intelligence gaps.**
10. **Sources.**

A new cluster is created when activity is tied together by at least one concrete
technical overlap (shared infrastructure, payload, tooling or a unique artifact). A
single source is enough. Activity that fits no cluster goes in the "Unclustered
activity" list in `clusters/README.md`. Clusters are never merged or renamed silently:
the PR description calls it out.

Each overlap is classified as one of three kinds:
- **Capability:** the kit, loader, staging names, request template or encryptor.
- **Infrastructure:** attacker-controlled infrastructure in an overlapping time window.
- **Operator:** an extortion contact, keys, or a hands-on-keyboard sequence.

Capability overlaps count once however unique. They are capped at low when the artifact
was public before the activity. High needs two kinds of overlap, at least one of them
not capability. A shared victim is never an overlap.

Corroboration counts independent observations (different intrusions or vantage
points), not reports.

### 6.8 AGENTS.md (the playbook)
Sections:

1. **What this repo is and who it is for.** One paragraph.
2. **Inputs.** A URL, or a saved copy in the git-ignored `sources/` folder (saved
   copies are never committed, for copyright reasons). If the URL is already in README
   or the CSVs, run in *reprocess* mode.
3. **Procedure.** Every step is required. Ingests run one at a time:
   0. Start from an up-to-date `main`. If another ingest PR is open, stop and tell
      the owner (exception: the v1 seed PRs, see §6.10).
   1. Read the whole report: every update, table and footnote, plus attached IOC
      files and rule gists. Use the first fetch method that gives a complete read,
      trying the next only if it fails or leaves parts unread: (a) the agent's web fetch tool, (b) a
      browser tool, (c) the page via https://markdown.new. A saved copy from the owner
      overrides all three. Record anything you still could not read (images,
      truncation, blocked fetches). Take indicator values only from a verbatim copy
      saved in `sources/`: one copy per document, made with the first of these methods
      that captures the values. The later methods are fallbacks for when an earlier one
      fails; do not run them all.
      - curl or Python urllib HTML
      - a raw GitHub file, linked by commit permalink
      - browser page text
      - markdown.new output
      - the owner's copy

      A fetch tool that returns a model's summary is not a verbatim copy. Decode HTML
      entities and Markdown escapes, then confirm each value by exact match. Values that
      cannot be confirmed go under Could not read.
   2. Extract the resource row, indicators, detection logic, activity, TTPs and claims,
      keeping each claim's hedging.
   3. Separate **observed**, **inferred** and **relayed** information. Vendor hedges
      ("our reading", "likely", "inference") carry through to confidence. Name the
      vantage point of each claim, and convert vendor-local times to UTC.
   4. Normalize and validate indicators. Never invent or "complete" a value. Check
      hash lengths against their type. Set `safe_to_block`.
   5. Merge with existing data. An existing indicator gets a new source row.
      Apply CONFLICT, VARIANT, SAME-EVENT? and WITHDRAWN as defined in §6.3, on every
      affected row and on the cluster page.
   6. Do cluster analysis. Classify overlaps (§6.7) and count independent
      observations against existing clusters. Assign with graded confidence and written
      evidence, or create a new cluster, or put the activity in Unclustered. Attribute
      to an actor only as strongly as the source does.
   7. Update detections.md: add, extend or merge entries.
   8. Update the README table, following the material-update rule.
   9. Run `python3 scripts/build.py` and then `python3 scripts/build.py --check` until
      both are clean.
   10. Create branch `ingest/<source-slug>-<yyyymmdd>`, with one report per PR. If
       `main` moved during the run, rebase, renumber new `C-NN` / `D-NN` IDs to the next
       free numbers, and repeat step 9. Open a PR using
       `templates/pr-description.md`. If there is no remote, or the agent cannot open
       PRs, keep the branch local, put the PR description in the commit message body,
       and print it. Never create a remote or push unless the owner has authorized it.
4. **Analytic standards.** Confidence definitions for high, medium and low. Consistent
   estimative language. Never upgrade a source's certainty. Prefer "not reported" to a
   guess. Record intelligence gaps.
5. **Style.** ISO dates, UTC times, defang rules, controlled vocabularies, cluster and
   detection ID rules.
6. **PR description template:** summary; new and changed resources; indicators added
   (with counts by type); cluster decisions with evidence and confidence; conflicts;
   what could not be read; cited sources not yet processed; playbook gaps; checks,
   including how many indicator values were verified against a verbatim copy.

### 6.9 scripts/build.py
Python 3 standard library only.

- `build.py` regenerates `indicators.md` from `indicators.csv`, with summary counts
  from `indicators-bulk.csv`.
- `build.py --check` regenerates in memory and fails if any of these hold:
  - `indicators.md` differs from what would be generated
  - CSV headers do not match exactly
  - a required field is empty
  - a value is outside its controlled vocabulary
  - a date is not ISO
  - a hash's length does not match its type
  - an IP or URL does not parse
  - a `cluster` value has no `clusters/C-NN-*.md` file
  - a `source_url` in either CSV does not appear in README.md
  - a network-type indicator value appears raw (not defanged) in any `.md` file
  - (indicator, source_url, source) is duplicated
  - rows of the same indicator disagree on `cluster` or `cluster_confidence`

  It prints every failure, not just the first.
- `test_build.py` uses small fixtures to cover the defang function, the generator and
  each check.

### 6.10 v1 content
The skeleton (all files in §6.1, with empty data) is the initial commit on `main`.
The PR-only rule applies to ingest runs, not to this initial build.

Then process the three seed reports through the playbook, one branch each. The
branches are stacked: each seed branch starts from the previous seed's branch, so the
build does not wait on merges. All of this stays local, with no GitHub repo and no
push. Each branch's commit message holds its PR description. Once the owner
authorizes publishing, the repo is created, `main` is pushed, and the three branches
become PRs that the owner reviews and merges in order. Order:
1. Huntress, https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet (broadest
   activity; also has the IOC CSV and rule gists)
2. Unit 42, https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
3. Lupovis, https://www.lupovis.io/blog/nemesiis-sorry-ransomware-loader (relays the
   public case and adds the loader kit)

Expected result: C-01 (Sorry loader kit) with cross-vendor evidence from all three
reports, hello.png as a probable link, the 154.201.91[.]13 GX bot checker as possibly
related (low) or unclustered with the reason, the staging paths recorded as a VARIANT
(or a CONFLICT with reasons), and the possible same incident in Unit 42's Sorry case
and the relayed r3nzsec case flagged. The playbook should decide any other
clusters (miners, webshell toolkits and so on); they are not pre-decided here.

## 7. Calls made by Claude (not discussed; owner may change)
- ISO dates (`2026-12-09`) in the README table instead of MOVEit's "9 Dec", because
  the campaign may cross into 2027.
- Cluster IDs `C-NN` and detection IDs `D-NN`.
- The CSV column set in §6.3, including `observation`, `safe_to_block` and the
  `CONFLICT:` convention in `notes`.
- One CSV row per (indicator, source report), edited in place on reprocess. `role`
  can hold several values, and `first_reported` keeps the date the source first
  published the indicator, so updates stay visible.
- Ingests run one at a time from an up-to-date `main`. The v1 seed PRs are stacked.
- The skeleton is the initial commit on `main`, which is the default branch.
- Fixed values in indicators; patterns and behaviors in detections.
- A "Vendor product coverage" section in detections.md.
- An "Unclustered activity" list, and the threshold for creating a cluster (§6.7).
- One report per PR, and the branch naming.
- License: MIT. Copied vendor rules keep their own license,
  stated inline.

## 8. Left to the builder
- Exact controlled-vocabulary lists beyond the starting sets above.
- Layout details of the generated `indicators.md`.
- Template wording.
- Test fixtures and test structure.
- GitHub Actions workflow details.
