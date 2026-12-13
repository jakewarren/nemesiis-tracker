import csv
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


if __name__ == "__main__":
    unittest.main()
