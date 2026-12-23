"""Each check passes on a small good playbook and fails on one planted fault."""

from __future__ import annotations

import contextlib
import datetime as dt
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check

TODAY = dt.date(2026, 1, 31)
ITEMS = """# Demo

- [ ] **DEMO-01** · must · all · Do the first thing.
  - Why: it matters.
  - Source: field experience
- [ ] **DEMO-02** · should · cli, web · Do the second thing.
  - Why: it matters too.
  - Source: [Example](https://example.com/)
"""
STACK = """# Demo stack

### Runner
- **Default:** [Alpha](https://example.com/a), because it is small.
- **Alternatives:** [Beta](https://example.com/b).
- **Don't use the default when:** you need Beta.
- **Licence:** Alpha MIT; Beta Apache-2.0.
- **Checked:** 2026-01-15
"""
README = "# Demo\n\n[Items](checklists/demo.md) and [stack](stacks/demo.md), see DEMO-01.\n"


class CheckTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.write("checklists/demo.md", ITEMS)
        self.write("stacks/demo.md", STACK)
        self.write("README.md", README)

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_check(self, today: dt.date = TODAY) -> check.Report:
        with contextlib.redirect_stdout(io.StringIO()):
            return check.run(self.root, today=today)

    def assert_error(self, text: str) -> None:
        errors = self.run_check().errors
        self.assertTrue(any(text in line for line in errors), f"{text!r} not in {errors}")

    def test_good_playbook_passes(self) -> None:
        report = self.run_check()
        self.assertEqual((report.errors, report.warnings), ([], []))

    def test_duplicate_id(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("DEMO-02", "DEMO-01"))
        self.assert_error("duplicate id DEMO-01")

    def test_prefix_shared_by_two_files(self) -> None:
        self.write("checklists/other.md", ITEMS.replace("-01", "-03").replace("-02", "-04"))
        self.assert_error("prefix DEMO already belongs to")

    def test_missing_source(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("  - Source: field experience\n", ""))
        self.assert_error("DEMO-01 has no '  - Source")

    def test_source_that_is_not_a_link(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("field experience", "a blog post"))
        self.assert_error("source is neither a link")

    def test_missing_why(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("  - Why: it matters.\n", ""))
        self.assert_error("DEMO-01 has no '  - Why")

    def test_unknown_priority_and_type(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("must · all", "urgent · toaster"))
        self.assert_error("unknown priority 'urgent'")
        self.assert_error("unknown project type ['toaster']")

    def test_malformed_item(self) -> None:
        self.write("checklists/demo.md", ITEMS.replace("**DEMO-01** ·", "DEMO-01"))
        self.assert_error("item is not")

    def test_broken_index_entry(self) -> None:
        self.write("README.md", README.replace("checklists/demo.md", "checklists/gone.md"))
        self.assert_error("broken link to checklists/gone.md")
        self.assert_error("index does not list checklists/demo.md")

    def test_broken_anchor(self) -> None:
        self.write("README.md", README.replace("stacks/demo.md", "stacks/demo.md#nowhere"))
        self.assert_error("no heading for the anchor")

    def test_mention_of_unknown_id(self) -> None:
        self.write("README.md", README.replace("DEMO-01", "DEMO-99"))
        self.assert_error("mentions DEMO-99")

    def test_stack_without_licence_field(self) -> None:
        self.write("stacks/demo.md", STACK.replace("- **Licence:** Alpha MIT; Beta Apache-2.0.\n", ""))
        self.assert_error("no 'Licence' field")

    def test_stack_tool_without_licence(self) -> None:
        self.write("stacks/demo.md", STACK.replace("; Beta Apache-2.0", ""))
        self.assert_error("gives no licence for Beta")

    def test_stack_dates(self) -> None:
        self.write("stacks/demo.md", STACK.replace("2026-01-15", "last week"))
        self.assert_error("not YYYY-MM-DD")
        self.write("stacks/demo.md", STACK.replace("2026-01-15", "2026-03-01"))
        self.assert_error("checked in the future")

    def test_old_stack_date_is_a_warning(self) -> None:
        self.write("stacks/demo.md", STACK)
        report = self.run_check(today=dt.date(2026, 12, 31))
        self.assertEqual(report.errors, [])
        self.assertIn("check it again", report.warnings[0])

    def test_plain_http_link(self) -> None:
        self.write("README.md", README + "[old](http://example.com/)\n")
        self.assert_error("use https")

    def test_code_blocks_are_ignored(self) -> None:
        self.write("README.md", README + "\n```text\n[x](missing.md) DEMO-99\n```\n")
        self.assertEqual(self.run_check().errors, [])


if __name__ == "__main__":
    unittest.main()
