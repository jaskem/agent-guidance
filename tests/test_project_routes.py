"""Exercise navigation to the shared task decision procedure, never agent judgment."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CYCLE = ROOT / "guidance/playbooks/work-cycle.md"


class ProjectRouteTests(unittest.TestCase):
    def test_project_decisions_are_reachable(self):
        heading = "### Project task decisions"
        sections = CYCLE.read_text(encoding="utf-8").splitlines()
        self.assertEqual(sections.count(heading), 1)
        anchor = heading.removeprefix("### ").lower().replace(" ", "-")
        link = re.compile(r"\]\(([^)#]*)#" + re.escape(anchor) + r"\)")
        for entry in ("guidance/KERNEL.md", "docs/METHOD-ROUTING.md",
                      "guidance/playbooks/delegation.md",
                      "guidance/playbooks/interruption-recovery.md",
                      "guidance/playbooks/work-cycle.md"):
            with self.subTest(entry=entry):
                source = ROOT / entry
                paths = link.findall(source.read_text(encoding="utf-8"))
                self.assertTrue(paths, f"missing project decision link in {entry}")
                for path in paths:
                    target = source.parent / path if path else source
                    self.assertEqual(target.resolve(), CYCLE.resolve())
