from __future__ import annotations

import csv
import ipaddress
import argparse
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

INDICATOR_HEADER = [
    "indicator", "type", "cve", "role", "context", "source", "source_url",
    "first_reported", "report_date", "first_seen", "last_seen", "observation",
    "confidence", "cluster", "cluster_confidence", "safe_to_block", "notes",
]
BULK_HEADER = ["indicator", "type", "cve", "role", "context", "source", "source_url", "report_date"]
TYPES = (
    "ipv4", "ipv6", "domain", "url", "ip_port", "sha256", "sha1", "md5", "file_path",
    "file_name", "scheduled_task", "registry_key", "mutex", "http_header", "user_agent",
    "tox_id", "crypto_key", "dotnet_module", "service_name", "command_line", "other",
)
ROLES = (
    "exploit_source", "scanner", "payload_host", "c2", "download_url", "payload", "loader",
    "webshell", "staging_path", "persistence", "ransom_note", "encryptor", "miner",
    "mining_pool", "tool", "marker", "crypto_material", "spoofed_host", "contact", "target", "other",
)
NETWORK_TYPES = ("ipv4", "ipv6", "domain", "url", "ip_port")

OPTIONAL = {"first_seen", "last_seen", "cluster", "cluster_confidence", "notes"}
LEVELS = {"high", "medium", "low"}
DOMAIN_RE = re.compile(r"^(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")
HASH_RE = {"md5": r"[0-9a-f]{32}", "sha1": r"[0-9a-f]{40}", "sha256": r"[0-9a-f]{64}"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SEEN_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?Z)?$")
WITHDRAWN_RE = re.compile(r"(?:^|; )WITHDRAWN\b")


def defang(value: str, type_: str) -> str:
    if type_ in ("ipv4", "ip_port"):
        ip, sep, port = value.partition(":")
        if "." not in ip:  # a decimal-integer host such as 3024601841 has no dot to defang
            return value
        return ip.rsplit(".", 1)[0] + "[.]" + ip.rsplit(".", 1)[1] + sep + port
    if type_ == "ipv6":
        return value.replace(":", "[:]", 1)
    if type_ == "domain":
        return value.replace(".", "[.]")
    if type_ == "url":
        scheme, rest = value.split("://", 1)
        scheme = scheme.lower()
        netloc = re.match(r"[^/?#]*", rest).group()
        rest = rest.replace(netloc, netloc.lower(), 1)  # hostname is lowercased by urlsplit
        netloc = re.match(r"[^/?#]*", rest).group()
        host = urlsplit(value).hostname or ""
        kind = "ipv6" if ":" in host else "ipv4" if re.fullmatch(r"[\d.]+", host) else "domain"
        return "hxxp" + scheme[4:] + "://" + netloc.replace(host, defang(host, kind), 1) + rest[len(netloc):]
    return value


def _seen_key(value: str) -> tuple[str, str]:
    return value[:10], (value[11:-1] + ":00")[:8]  # HH:MM and HH:MM:SS compare alike


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, restval="")
        rows = list(reader)
        return list(reader.fieldnames or []), rows


def _http_url_ok(value: str) -> bool:
    try:
        p = urlsplit(value)
        return p.scheme in ("http", "https") and bool(p.hostname)
    except ValueError:
        return False


def _value_problem(value: str, type_: str) -> str | None:
    if type_ in ("ipv4", "ipv6"):
        try:
            ok = ipaddress.ip_address(value).version == (4 if type_ == "ipv4" else 6)
        except ValueError:
            ok = False
        return None if ok else f"not a valid {type_} address"
    if type_ == "domain":
        return None if DOMAIN_RE.match(value) else "not a raw lowercase domain"
    if type_ == "url":
        host = urlsplit(value).netloc if _http_url_ok(value) else ""
        raw = value.split("://", 1)[0] + "://" + host if host else ""
        if raw and (raw != raw.lower()):
            return "URL scheme and host must be lowercase"
        return None if host and "[" not in host else "not a raw http(s) URL"
    if type_ in HASH_RE:
        return None if re.fullmatch(HASH_RE[type_], value) else f"not a lowercase {type_} hex digest"
    if type_ == "ip_port":
        ip, _, port = value.partition(":")
        try:
            ipaddress.IPv4Address(ip)
            ok = port.isdigit() and 1 <= int(port) <= 65535
        except ValueError:
            ok = False
        return None if ok else "not <ipv4>:<port>"
    return None


def _check_rows(header, expected, rows, label, track_clusters):
    if header != expected:
        return [f"{label}: header: expected {expected}, found {header}"]
    errors: list[str] = []
    seen: set[tuple[str, str, str]] = set()
    clusters: dict[str, tuple[str, str]] = {}
    blockable: dict[str, str] = {}
    for n, r in enumerate(rows, start=2):
        def bad(col, problem):
            errors.append(f"{label}: row {n}: {col}: {problem}")

        if r.get(None):
            bad("row", f"{len(r[None])} extra cell(s)")
        for col in expected:
            v = r.get(col) or ""
            if "\n" in v or "\r" in v:
                bad(col, "must not contain newlines")
            if not v and col not in OPTIONAL:
                bad(col, "required")
        g = lambda c: r.get(c) or ""
        if g("type") and g("type") not in TYPES:
            bad("type", f"unknown type {g('type')!r}")
        for c in g("cve").split(";") if g("cve") else []:
            if not re.fullmatch(r"CVE-\d{4}-\d{4,}", c):
                bad("cve", f"invalid CVE id {c!r}")
        for ro in g("role").split(";") if g("role") else []:
            if ro not in ROLES:
                bad("role", f"unknown role {ro!r}")
        parsed = {}
        for c in ("first_reported", "report_date"):
            if g(c):
                try:
                    if not DATE_RE.match(g(c)):
                        raise ValueError
                    parsed[c] = date.fromisoformat(g(c))
                except ValueError:
                    bad(c, "must be a valid YYYY-MM-DD date")
        if len(parsed) == 2 and parsed["first_reported"] > parsed["report_date"]:
            bad("first_reported", "must not be after report_date")
        for c in ("first_seen", "last_seen"):
            if g(c) and not SEEN_RE.match(g(c)):
                bad(c, "must be YYYY-MM-DD or YYYY-MM-DDTHH:MM[:SS]Z")
        if SEEN_RE.match(g("first_seen")) and SEEN_RE.match(g("last_seen")):
            # compare times only when both have one; a bare date covers the whole day
            k = 2 if "T" in g("first_seen") and "T" in g("last_seen") else 1
            if _seen_key(g("first_seen"))[:k] > _seen_key(g("last_seen"))[:k]:
                bad("first_seen", "must not be after last_seen")
        if g("observation") and g("observation") not in {"first-hand", "relayed", "inferred"}:
            bad("observation", "must be first-hand, relayed or inferred")
        for c in ("confidence", "cluster_confidence"):
            if g(c) and g(c) not in LEVELS:
                bad(c, "must be high, medium or low")
        if g("cluster") and not re.fullmatch(r"C-\d{2}", g("cluster")):
            bad("cluster", "must look like C-NN")
        if bool(g("cluster")) != bool(g("cluster_confidence")):
            bad("cluster", "cluster and cluster_confidence must be set together")
        if g("safe_to_block") and g("safe_to_block") not in {"yes", "no"}:
            bad("safe_to_block", "must be yes or no")
        if g("safe_to_block") == "yes" and WITHDRAWN_RE.search(g("notes")):
            bad("safe_to_block", "must be no on a WITHDRAWN row")
        if g("source_url") and not _http_url_ok(g("source_url")):
            bad("source_url", "must be an http(s) URL")
        if g("indicator") != g("indicator").strip() or not g("indicator").isprintable():
            bad("indicator", "leading/trailing whitespace or an invisible or control character")
        if g("indicator") and g("type") in TYPES:
            problem = _value_problem(g("indicator"), g("type"))
            if problem:
                bad("indicator", problem)
        key = (g("indicator"), g("source_url"), g("source"))
        if key in seen:
            bad("indicator", "duplicate (indicator, source_url, source)")
        seen.add(key)
        if track_clusters:
            pair = (g("cluster"), g("cluster_confidence"))
            if g("indicator") in clusters and clusters[g("indicator")] != pair:
                bad("cluster", "cluster/cluster_confidence disagree with an earlier row for this indicator")
            clusters.setdefault(g("indicator"), pair)
            if g("indicator") in blockable and blockable[g("indicator")] != g("safe_to_block"):
                bad("safe_to_block", "disagrees with an earlier row for this indicator")
            blockable.setdefault(g("indicator"), g("safe_to_block"))
    return errors


def check_indicators(header: list[str], rows: list[dict[str, str]], label: str = "indicators.csv") -> list[str]:
    return _check_rows(header, INDICATOR_HEADER, rows, label, True)


def check_bulk(header: list[str], rows: list[dict[str, str]], label: str = "indicators-bulk.csv") -> list[str]:
    return _check_rows(header, BULK_HEADER, rows, label, False)


# <PID>-style placeholders, and %VAR% environment variables outside URLs (where % is an escape); a literal * is not a pattern.
PATTERN_RE = re.compile(r"<[^<>]+>")
ENV_VAR_RE = re.compile(r"%[A-Za-z_][\w()]*%")


def _code(value: str) -> str:
    return f"`` {value} ``" if "`" in value else f"`{value}`"


def render_indicators_md(rows: list[dict[str, str]], bulk_rows: list[dict[str, str]], cluster_paths: dict[str, str]) -> str:
    groups: dict[tuple[str, str], list[dict[str, str]]] = {}
    for r in rows:
        groups.setdefault((r["type"], r["indicator"]), []).append(r)
    out = [
        "# Indicators",
        "",
        "> Generated from `indicators.csv` by `scripts/build.py`. Do not edit by hand.",
        "> All values are defanged. The raw values live in `indicators.csv`.",
        "",
    ]
    if not rows:
        out += ["No indicators yet.", ""]
    else:
        per_type = {t: sum(1 for k in groups if k[0] == t) for t in TYPES}
        per_cluster: dict[str, int] = {}
        for k, rs in groups.items():
            for c in {r["cluster"] for r in rs if r["cluster"]}:
                per_cluster[c] = per_cluster.get(c, 0) + 1
        out += ["## Summary", "", "| Type | Distinct indicators |", "| --- | --- |"]
        out += [f"| {t} | {n} |" for t, n in per_type.items() if n]
        if per_cluster:
            out += ["", "| Cluster | Distinct indicators |", "| --- | --- |"]
            out += [f"| {c} | {n} |" for c, n in sorted(per_cluster.items())]
        out.append("")
    if bulk_rows:
        per_source: dict[tuple[str, str], list[dict[str, str]]] = {}
        for r in bulk_rows:
            per_source.setdefault((r["source"], r["source_url"]), []).append(r)
        out += ["## Bulk lists", "", "Full lists are in [indicators-bulk.csv](indicators-bulk.csv).", "",
                "| Source | Rows | Report date |", "| --- | --- | --- |"]
        for (src, url), rs in sorted(per_source.items()):
            out.append(f"| [{src}]({url}) | {len(rs)} | {', '.join(sorted({r['report_date'] for r in rs}))} |")
        out.append("")
    for t in TYPES:
        values = sorted(v for ty, v in groups if ty == t)
        if not values:
            continue
        out += [f"## {t}", ""]
        for v in values:
            rs = groups[(t, v)]
            pairs = sorted({(r["cluster"], r["cluster_confidence"]) for r in rs if r["cluster"]})
            clusters = ", ".join(
                (f"[{c}]({cluster_paths[c]})" if c in cluster_paths else c) + f" ({conf})" for c, conf in pairs)
            meta = [f"type: {t}"]
            if clusters:
                meta.append(f"clusters: {clusters}")
            if any(r["safe_to_block"] == "no" for r in rs):
                meta.append("⚠ Do not block")
            if PATTERN_RE.search(v) or (t != "url" and ENV_VAR_RE.search(v)):
                meta.append("⚠ pattern, not a literal value")
            out += [f"### {_code(defang(v, t))}", "", " · ".join(meta), ""]
            for r in sorted(rs, key=lambda r: (r["first_reported"], r["source"], sorted(r.items()))):
                parts = [f"[{r['source']}]({r['source_url']})", f"first reported {r['first_reported']}",
                         f"report date {r['report_date']}", f"roles: {r['role'].replace(';', ', ')}",
                         f"{r['observation']}, confidence {r['confidence']}", r["context"]]
                if r["first_seen"]:
                    parts.append(f"first seen {r['first_seen']}")
                if r["last_seen"]:
                    parts.append(f"last seen {r['last_seen']}")
                if r["notes"]:
                    parts.append(r["notes"])
                out.append("- " + "; ".join(parts))
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


ROOT = Path(__file__).resolve().parent.parent
CLUSTER_PAGE_RE = re.compile(r"^(C-\d{2})-.+\.md$")


def find_cluster_pages(root: Path) -> dict[str, list[str]]:
    pages: dict[str, list[str]] = {}
    for p in sorted((root / "clusters").glob("*.md")):
        m = CLUSTER_PAGE_RE.match(p.name)
        if m:
            pages.setdefault(m.group(1), []).append(p.relative_to(root).as_posix())
    return pages


def _load(root: Path):
    """Return (rows, bulk_rows, errors, fatal); fatal means a CSV is missing or its header is wrong."""
    errors, data, fatal = [], {}, False
    for name, expected, check in (("indicators.csv", INDICATOR_HEADER, check_indicators),
                                  ("indicators-bulk.csv", BULK_HEADER, check_bulk)):
        if not (root / name).is_file():
            errors.append(f"{name}: missing")
            fatal = True
            continue
        try:
            header, rows = read_csv(root / name)
        except (csv.Error, UnicodeDecodeError) as e:
            errors.append(f"{name}: cannot read (save it as UTF-8 CSV): {e}")
            fatal = True
            continue
        errors += check(header, rows, name)
        fatal |= header != expected
        data[name] = rows
    return data.get("indicators.csv", []), data.get("indicators-bulk.csv", []), errors, fatal


def _render(root: Path, rows, bulk) -> str:
    paths = {cid: p[0] for cid, p in find_cluster_pages(root).items()}
    return render_indicators_md(rows, bulk, paths)


def build(root: Path) -> list[str]:
    rows, bulk, errors, _ = _load(root)
    if errors:
        return errors
    (root / "indicators.md").write_text(_render(root, rows, bulk), encoding="utf-8")
    return []


def _raw_values(rows, bulk) -> set[str]:
    unsafe = {r["indicator"] for r in rows if r["safe_to_block"] == "no"}
    return {r["indicator"] for r in [*rows, *bulk] if r["type"] in NETWORK_TYPES} - unsafe


def _markdown_files(root: Path):
    for p in sorted(root.rglob("*.md")):
        parts = p.relative_to(root).parts
        # Skip docs, saved sources and every top-level dot directory (.git, .superpowers, .claude).
        if len(parts) > 1 and (parts[0] in ("docs", "sources") or parts[0].startswith(".")):
            continue
        yield p


def check_repo(root: Path) -> list[str]:
    rows, bulk, errors, fatal = _load(root)
    if fatal:  # the remaining checks need the columns
        return errors
    pages = find_cluster_pages(root)
    if not errors:  # rendering assumes valid rows
        md = root / "indicators.md"
        if not md.is_file() or md.read_text(encoding="utf-8") != _render(root, rows, bulk):
            errors.append("indicators.md: out of date, run python3 scripts/build.py")
    for cid in sorted({r["cluster"] for r in rows if r.get("cluster")} - pages.keys()):
        errors.append(f"cluster {cid}: used in indicators.csv but has no page in clusters/")
    for cid, paths in sorted(pages.items()):
        if len(paths) > 1:
            errors.append(f"cluster {cid}: more than one page ({', '.join(paths)})")
    readme = root / "README.md"
    readme_text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    for url in sorted({r["source_url"] for r in [*rows, *bulk]}):
        if url not in readme_text:
            errors.append(f"README.md: source_url not listed: {url}")
    values = sorted(_raw_values(rows, bulk))
    for p in _markdown_files(root):
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(root).as_posix()
        for v in values:
            if v in text and re.search(
                r"(?<![A-Za-z0-9.\-])" + re.escape(v) + r"(?![A-Za-z0-9\-])(?!\.[A-Za-z0-9])", text
            ):
                errors.append(f"{rel}: raw indicator {v!r} (defang it)")
    return errors


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(description="Build indicators.md or check the repo.")
    ap.add_argument("--check", action="store_true", help="validate the repo without writing")
    args = ap.parse_args(argv)
    errors = check_repo(root) if args.check else build(root)
    if errors:
        print("\n".join(errors), file=sys.stderr if args.check else sys.stdout)
        return 1
    print("OK" if args.check else "Wrote indicators.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
