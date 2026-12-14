import contextlib
import csv
import io
import tempfile
import unittest
from pathlib import Path

import build

URL_A = "https://vendor-a.example/report"


def row(**overrides):
    r = {
        "indicator": "192.0.2.10", "type": "ipv4", "cve": "CVE-2026-142748",
        "role": "exploit_source;payload_host", "context": "Serves the loader",
        "source": "Vendor A", "source_url": URL_A,
        "first_reported": "2026-12-09", "report_date": "2026-12-12",
        "first_seen": "2026-12-09T04:30:00Z", "last_seen": "",
        "observation": "first-hand", "confidence": "high",
        "cluster": "C-01", "cluster_confidence": "medium",
        "safe_to_block": "yes", "notes": "",
    }
    r.update(overrides)
    return r


def bulk_row(**overrides):
    r = {k: row()[k] for k in build.BULK_HEADER}
    r.update(overrides)
    return r


def errs(*rows):
    return build.check_indicators(build.INDICATOR_HEADER, list(rows))


class TestDefang(unittest.TestCase):
    def test_ipv4_last_dot_only(self):
        self.assertEqual(build.defang("192.0.2.10", "ipv4"), "192.0.2[.]10")

    def test_ipv6_first_colon(self):
        self.assertEqual(build.defang("2001:db8::1", "ipv6"), "2001[:]db8::1")

    def test_domain_every_dot(self):
        self.assertEqual(build.defang("bad.example.com", "domain"), "bad[.]example[.]com")

    def test_url_scheme_and_host_only(self):
        self.assertEqual(build.defang("http://192.0.2.10:8080/data.js", "url"), "hxxp://192.0.2[.]10:8080/data.js")
        self.assertEqual(build.defang("https://cdn.example.net/a.b", "url"), "hxxps://cdn[.]example[.]net/a.b")
        self.assertEqual(build.defang("http://3024601841:1999/c", "url"), "hxxp://3024601841:1999/c")

    def test_url_defang_never_leaves_live_host(self):
        self.assertEqual(build.defang("HTTP://Bad.Example/x", "url"), "hxxp://bad[.]example/x")

    def test_ip_port_defangs_ip_part(self):
        self.assertEqual(build.defang("192.0.2.10:8080", "ip_port"), "192.0.2[.]10:8080")

    def test_other_types_unchanged(self):
        self.assertEqual(build.defang(r"C:\Windows\Temp\o_x.txt", "file_path"), r"C:\Windows\Temp\o_x.txt")


class TestCheckIndicators(unittest.TestCase):
    def test_valid_row(self):
        self.assertEqual(errs(row()), [])

    def test_header_mismatch_is_single_error(self):
        e = build.check_indicators(build.INDICATOR_HEADER[:-1], [row()])
        self.assertEqual(len(e), 1)
        self.assertIn("header", e[0])

    def test_vocabularies(self):
        self.assertIn("row 2: type", errs(row(type="ip"))[0])
        self.assertIn("row 2: role", errs(row(role="exploit_source;boss"))[0])
        self.assertIn("row 2: observation", errs(row(observation="seen"))[0])
        self.assertEqual(errs(row(observation="inferred")), [])
        self.assertEqual(errs(row(role="target")), [])
        self.assertIn("row 2: confidence", errs(row(confidence="sure"))[0])
        self.assertIn("row 2: safe_to_block", errs(row(safe_to_block="maybe"))[0])
        self.assertIn("row 2: cve", errs(row(cve="CVE-26-1"))[0])

    def test_required_fields(self):
        for col in ("indicator", "type", "cve", "role", "context", "source", "source_url",
                    "first_reported", "report_date", "observation", "confidence", "safe_to_block"):
            with self.subTest(col=col):
                self.assertTrue(any(f"row 2: {col}" in e for e in errs(row(**{col: ""}))))

    def test_optional_fields_may_be_empty(self):
        self.assertEqual(errs(row(first_seen="", last_seen="", cluster="", cluster_confidence="", notes="")), [])

    def test_cluster_and_confidence_go_together(self):
        self.assertTrue(errs(row(cluster="C-01", cluster_confidence="")))
        self.assertTrue(errs(row(cluster="", cluster_confidence="high")))
        self.assertIn("row 2: cluster", errs(row(cluster="NEM-C01"))[0])

    def test_dates(self):
        self.assertIn("row 2: report_date", errs(row(report_date="12/12/2026"))[0])
        self.assertIn("row 2: first_seen", errs(row(first_seen="2026-12-09T04:30:00"))[0])
        self.assertEqual(errs(row(first_seen="2026-12-09")), [])
        self.assertIn("row 2: first_reported", errs(row(first_reported="2026-12-13"))[0])

    def test_hashes(self):
        self.assertTrue(errs(row(type="sha256", indicator="ab" * 16)))
        self.assertTrue(errs(row(type="sha256", indicator="AB" * 32)))
        self.assertTrue(errs(row(type="md5", indicator="zz" * 16)))
        self.assertEqual(errs(row(type="sha256", indicator="ab" * 32)), [])
        self.assertEqual(errs(row(type="sha1", indicator="ab" * 20)), [])

    def test_network_values_must_be_raw_and_valid(self):
        self.assertTrue(errs(row(indicator="192.0.2[.]10")))
        self.assertTrue(errs(row(indicator="999.0.2.10")))
        self.assertTrue(errs(row(type="url", indicator="hxxp://bad.example/x")))
        self.assertTrue(errs(row(type="domain", indicator="Bad.Example.com")))
        self.assertTrue(errs(row(type="domain", indicator="bad[.]example")))
        self.assertEqual(errs(row(type="url", indicator="http://bad.example:8080/x?y=1")), [])
        self.assertEqual(errs(row(type="ipv6", indicator="2001:db8::1")), [])
        self.assertEqual(errs(row(type="ip_port", indicator="192.0.2.10:8080")), [])
        self.assertTrue(errs(row(type="ip_port", indicator="192.0.2.10")))
        self.assertTrue(errs(row(type="ip_port", indicator="192.0.2.10:70000")))

    def test_url_scheme_and_host_must_be_lowercase(self):
        self.assertTrue(errs(row(type="url", indicator="http://Bad.Example/x")))
        self.assertTrue(errs(row(type="url", indicator="HTTP://bad.example/x")))
        self.assertEqual(errs(row(type="url", indicator="http://bad.example/X")), [])

    def test_source_url_must_be_http(self):
        self.assertTrue(errs(row(source_url="vendor-a.example/report")))

    def test_newlines_rejected(self):
        self.assertIn("row 2: context", errs(row(context="one\ntwo"))[0])

    def test_duplicate_indicator_and_source(self):
        self.assertIn("row 3", errs(row(), row())[0])
        self.assertEqual(errs(row(), row(source_url="https://vendor-b.example/r")), [])
        self.assertEqual(errs(row(), row(source="Vendor A (via r3nzsec)", observation="relayed")), [])

    def test_cluster_must_agree_across_rows(self):
        e = errs(row(), row(source_url="https://vendor-b.example/r", cluster_confidence="high"))
        self.assertTrue(any("row 3: cluster" in x for x in e))
        self.assertEqual(errs(row(), row(source_url="https://vendor-b.example/r")), [])

    def test_safe_to_block_must_agree_across_rows(self):
        e = errs(row(), row(source_url="https://vendor-b.example/r", safe_to_block="no"))
        self.assertTrue(any("row 3: safe_to_block" in x for x in e))

    def test_withdrawn_value_is_not_blockable(self):
        self.assertIn("row 2: safe_to_block", errs(row(notes="WITHDRAWN 2026-12-14: corrected to 192.0.2.11"))[0])
        self.assertEqual(errs(row(safe_to_block="no", confidence="low", notes="WITHDRAWN 2026-12-14: no longer listed")), [])

    def test_first_seen_not_after_last_seen(self):
        self.assertIn("row 2: first_seen", errs(row(first_seen="2026-12-10", last_seen="2026-12-09"))[0])
        self.assertTrue(errs(row(first_seen="2026-12-09T05:00Z", last_seen="2026-12-09T04:30:05Z")))
        for fs, ls in (("2026-12-09T04:30Z", "2026-12-09T04:30:05Z"), ("2026-12-09T23:00Z", "2026-12-09"),
                       ("2026-12-09", "2026-12-09T00:01Z")):
            with self.subTest(fs=fs, ls=ls):
                self.assertEqual(errs(row(first_seen=fs, last_seen=ls)), [])

    def test_indicator_whitespace_and_invisible_characters(self):
        for v in (" evil.exe", "evil.exe ", "evil x.exe", "evil​x.exe", "evil\tx.exe"):
            with self.subTest(v=repr(v)):
                self.assertTrue(any("row 2: indicator" in e for e in errs(row(type="file_name", indicator=v))))
        self.assertEqual(errs(row(type="command_line", indicator="cmd /c whoami")), [])

    def test_every_error_reported(self):
        self.assertGreaterEqual(len(errs(row(type="ip"), row(indicator="192.0.2.11", confidence="sure"))), 2)


class TestCheckBulk(unittest.TestCase):
    def test_valid_bulk_row(self):
        self.assertEqual(build.check_bulk(build.BULK_HEADER, [bulk_row()]), [])

    def test_bulk_row_validated(self):
        e = build.check_bulk(build.BULK_HEADER, [bulk_row(type="ip")])
        self.assertIn("indicators-bulk.csv: row 2: type", e[0])


class TestReadCsv(unittest.TestCase):
    def test_bom_and_crlf(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "indicators.csv")
            with p.open("w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=build.INDICATOR_HEADER, lineterminator="\r\n")
                w.writeheader()
                w.writerow(row())
            header, rows = build.read_csv(p)
            self.assertEqual(header, build.INDICATOR_HEADER)
            self.assertEqual(build.check_indicators(header, rows), [])



def render(rows, bulk=(), paths=None):
    return build.render_indicators_md(list(rows), list(bulk), paths if paths is not None else {"C-01": "clusters/C-01-test.md"})


class TestRender(unittest.TestCase):
    def test_empty(self):
        out = render([])
        self.assertIn("Do not edit by hand", out)
        self.assertIn("No indicators yet", out)

    def test_one_entry_per_indicator_with_every_source(self):
        out = render([row(), row(source="Vendor B", source_url="https://vendor-b.example/r", context="Beacon target")])
        self.assertEqual(out.count("### `192.0.2[.]10`"), 1)
        self.assertIn("Vendor A", out)
        self.assertIn("Vendor B", out)
        self.assertIn("Beacon target", out)
        self.assertNotIn("192.0.2.10", out)

    def test_summary_counts_by_type_and_cluster(self):
        lines = render([row(), row(indicator="192.0.2.11")]).splitlines()
        self.assertTrue(any("ipv4" in l and "| 2 |" in l for l in lines))
        self.assertTrue(any("C-01" in l and "| 2 |" in l for l in lines))

    def test_do_not_block_marker(self):
        self.assertIn("Do not block", render([row(type="domain", indicator="shared.example", safe_to_block="no")]))
        self.assertNotIn("Do not block", render([row()]))

    def test_conflict_note_shown(self):
        self.assertIn("CONFLICT: Vendor B gives another path", render([row(notes="CONFLICT: Vendor B gives another path")]))
        self.assertIn("WITHDRAWN 2026-12-14: removed by vendor", render([row(notes="WITHDRAWN 2026-12-14: removed by vendor")]))

    def test_pattern_marker(self):
        v = r"C:\ProgramData\DeviceHealth_<10hex>\project.xml"
        self.assertIn("pattern, not a literal value", render([row(type="file_path", indicator=v)]))
        self.assertNotIn("pattern, not a literal value", render([row()]))
        for env in (r"%TEMP%\x.exe", r"%CD%\x.exe"):
            with self.subTest(env=env):
                self.assertIn("pattern, not a literal value", render([row(type="file_path", indicator=env)]))
        for literal in (r'cmd /c findstr /s /i "nemesis" C:\inetpub\*.config',  # a real * is not a placeholder
                        "https://bad.example/a%E2%80%99b",  # URL percent-encoding is not %VAR%
                        "http://bad.example/scripts/..%c0%af..%c0%afwindows%c0%afsystem32/cmd.exe"):
            with self.subTest(literal=literal):
                t = "url" if literal.startswith("http") else "command_line"
                self.assertNotIn("pattern, not a literal value", render([row(type=t, indicator=literal)]))

    def test_markdown_special_characters_render_literally(self):
        v = r"C:\ProgramData\DeviceHealth_<10 hex>\project.xml"
        self.assertIn("`" + v + "`", render([row(type="file_path", indicator=v)]))
        self.assertIn("`` a`b ``", render([row(type="other", indicator="a`b")]))

    def test_cluster_link_and_confidence(self):
        self.assertIn("[C-01](clusters/C-01-test.md) (medium)", render([row()]))
        self.assertIn("C-01 (medium)", render([row()], paths={}))

    def test_sections_follow_type_order(self):
        out = render([row(type="domain", indicator="bad.example"), row()])
        self.assertLess(out.index("## ipv4"), out.index("## domain"))

    def test_deterministic(self):
        rows = [row(), row(indicator="192.0.2.11"), row(source="Vendor B", source_url="https://vendor-b.example/r")]
        self.assertEqual(render(rows), render(reversed(rows)))

    def test_bulk_summary_counts_per_source(self):
        bulk = [bulk_row(indicator=f"198.51.100.{i}", source="Vendor X", source_url="https://x.example/list.csv") for i in range(3)]
        out = render([], bulk)
        self.assertTrue(any("Vendor X" in l and "| 3 |" in l for l in out.splitlines()))


def make_repo(d, rows=(), bulk=(), readme_urls=None, pages=("clusters/C-01-test.md",), extra=None):
    root = Path(d)
    (root / "clusters").mkdir()
    for p in pages:
        (root / p).write_text("# C-01: Test\n", encoding="utf-8")
    for name, header, data in (("indicators.csv", build.INDICATOR_HEADER, rows),
                               ("indicators-bulk.csv", build.BULK_HEADER, bulk)):
        with (root / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header)
            w.writeheader()
            w.writerows(data)
    urls = readme_urls if readme_urls is not None else sorted({r["source_url"] for r in [*rows, *bulk]})
    (root / "README.md").write_text("# T\n" + "\n".join(f"[src]({u})" for u in urls) + "\n", encoding="utf-8")
    for rel, text in (extra or {}).items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    assert build.build(root) == []
    return root


class TestRepo(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.d = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def test_clean_repo_passes(self):
        self.assertEqual(build.check_repo(make_repo(self.d, [row()])), [])

    def test_empty_repo_passes(self):
        self.assertEqual(build.check_repo(make_repo(self.d)), [])

    def test_stale_indicators_md(self):
        root = make_repo(self.d, [row()])
        (root / "indicators.md").write_text("edited by hand\n", encoding="utf-8")
        self.assertTrue(any("indicators.md" in e and "out of date" in e for e in build.check_repo(root)))

    def test_cluster_without_page(self):
        root = make_repo(self.d, [row(cluster="C-02")])
        self.assertTrue(any("C-02" in e for e in build.check_repo(root)))

    def test_two_pages_for_one_cluster(self):
        root = make_repo(self.d, [row()], pages=("clusters/C-01-a.md", "clusters/C-01-b.md"))
        self.assertTrue(any("C-01" in e for e in build.check_repo(root)))

    def test_source_url_missing_from_readme(self):
        root = make_repo(self.d, [row()], readme_urls=[])
        self.assertTrue(any(URL_A in e for e in build.check_repo(root)))

    def test_raw_network_value_in_markdown(self):
        root = make_repo(self.d, [row()], extra={"clusters/C-01-test.md": "Seen from 192.0.2.10.\n"})
        self.assertTrue(any("192.0.2.10" in e and "C-01-test.md" in e for e in build.check_repo(root)))

    def test_raw_check_skips_shared_infrastructure(self):
        root = make_repo(self.d, [row(type="domain", indicator="github.com", safe_to_block="no")],
                         extra={"detections.md": "[github.com/org/rules](https://github.com/org/rules)\n"})
        self.assertEqual(build.check_repo(root), [])

    def test_raw_check_needs_whole_value(self):
        root = make_repo(self.d, [row(indicator="192.0.2.1"),
                                  row(type="domain", indicator="bad.example", source_url="https://vendor-b.example/r")],
                         extra={"detections.md": "192.0.2.10 and notbad.example are different\n"})
        self.assertEqual(build.check_repo(root), [])

    def test_docs_and_sources_not_scanned(self):
        root = make_repo(self.d, [row()], extra={"docs/plan.md": "192.0.2.10\n", "sources/copy.md": "192.0.2.10\n"})
        self.assertEqual(build.check_repo(root), [])

    def test_dot_directories_not_scanned(self):
        root = make_repo(self.d, [row()], extra={".superpowers/notes.md": "192.0.2.10\n", ".claude/x.md": "192.0.2.10\n"})
        self.assertEqual(build.check_repo(root), [])

    def test_missing_csv_is_an_error_not_a_crash(self):
        root = make_repo(self.d, [row()])
        (root / "indicators.csv").unlink()
        self.assertTrue(any("indicators.csv" in e for e in build.check_repo(root)))

    def test_malformed_csv_returns_errors_not_exceptions(self):
        root = make_repo(self.d, [row()])
        (root / "indicators.csv").write_text("indicator,type\n192.0.2.10,ipv4\n", encoding="utf-8")
        self.assertTrue(build.check_repo(root))
        with (root / "indicators.csv").open("w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows([build.INDICATOR_HEADER, ["192.0.2.10", "ipv4"]])
        self.assertTrue(build.check_repo(root))

    def test_unreadable_csv_is_an_error_not_a_crash(self):
        root = make_repo(self.d, [row()])
        header = ",".join(build.INDICATOR_HEADER) + "\n"
        (root / "indicators.csv").write_bytes(header.encode() + "café.exe,file_name\n".encode("cp1252"))
        self.assertTrue(any("indicators.csv" in e for e in build.check_repo(root)))
        (root / "indicators.csv").write_text(header + '"' + "x" * 200000 + '",other\n', encoding="utf-8")
        self.assertTrue(any("indicators.csv" in e for e in build.check_repo(root)))
        self.assertTrue(build.build(root))

    def test_short_optional_cell_does_not_crash(self):
        root = make_repo(self.d, [row(), row(indicator="192.0.2.11")])
        lines = (root / "indicators.csv").read_text(encoding="utf-8").splitlines()
        self.assertTrue(lines[1].endswith(","))  # notes is the last, empty column
        lines[1] = lines[1][:-1]  # drop the trailing notes cell entirely
        (root / "indicators.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertEqual(build.build(root), [])
        self.assertEqual(build.check_repo(root), [])

    def test_row_with_extra_cell_is_an_error(self):
        root = make_repo(self.d, [row()])
        with (root / "indicators.csv").open("a", encoding="utf-8") as f:
            f.write(",".join(row()[c] for c in build.INDICATOR_HEADER) + ",extra\n")
        self.assertTrue(any("extra cell" in e for e in build.check_repo(root)))

    def test_row_errors_do_not_hide_other_failures(self):
        root = make_repo(self.d, [row()], extra={"clusters/C-01-test.md": "Seen from 192.0.2.10.\n"})
        with (root / "indicators.csv").open("a", encoding="utf-8") as f:
            f.write(",".join(row(indicator="192.0.2.11", type="bogus")[c] for c in build.INDICATOR_HEADER) + "\n")
        errs_ = build.check_repo(root)
        self.assertTrue(any("unknown type" in e for e in errs_))
        self.assertTrue(any("raw indicator '192.0.2.10'" in e for e in errs_))

    def test_safe_to_block_no_applies_to_the_value(self):
        root = make_repo(self.d, [row(type="domain", indicator="github.com", safe_to_block="no"),
                                  row(type="domain", indicator="github.com", safe_to_block="no", source_url="https://vendor-b.example/r")],
                         bulk=[bulk_row(indicator="github.com", type="domain")],
                         extra={"detections.md": "see github.com/org/rules\n"})
        self.assertEqual(build.check_repo(root), [])

    def test_main_exit_codes(self):
        root = make_repo(self.d, [row()])
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(build.main(["--check"], root=root), 0)
            (root / "indicators.md").unlink()
            self.assertEqual(build.main(["--check"], root=root), 1)
            self.assertEqual(build.main([], root=root), 0)
        self.assertTrue((root / "indicators.md").exists())


class TestAgentsMd(unittest.TestCase):
    text = (Path(__file__).resolve().parent.parent / "AGENTS.md").read_text(encoding="utf-8") \
        if (Path(__file__).resolve().parent.parent / "AGENTS.md").exists() else ""

    def test_required_sections(self):
        for h in ("## What this repo is", "## Inputs", "## Procedure", "## Confidence",
                  "## Analytic standards", "## Style", "## Git and publishing"):
            with self.subTest(h=h):
                self.assertIn(h, self.text)

    def test_required_conventions(self):
        for term in ("CONFLICT:", "VARIANT:", "SAME-EVENT?:", "WITHDRAWN", "verbatim copy",
                     "https://markdown.new/", "capability", "operator"):
            with self.subTest(term=term):
                self.assertIn(term, self.text)

    def test_lists_every_vocabulary_value(self):
        for v in (*build.TYPES, *build.ROLES):
            with self.subTest(v=v):
                self.assertIn(f"`{v}`", self.text)


if __name__ == "__main__":
    unittest.main()
