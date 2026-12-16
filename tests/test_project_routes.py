"""Exercise navigation between playbooks, never agent judgment."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CYCLE = ROOT / "guidance/playbooks/work-cycle.md"


class ProjectRouteTests(unittest.TestCase):
    def test_swarm_route_before_dispatch_and_during_execution(self):
        target = CYCLE.with_name("delegation.md")
        heading = "### Bounded swarms"
        self.assertEqual(target.read_text(encoding="utf-8").splitlines().count(heading), 1)
        cycle = CYCLE.read_text(encoding="utf-8")
        for section in ("Choose a proportionate route", "Execute ready work"):
            with self.subTest(section=section):
                body = cycle.split(section + "\n", 1)[1].split("\n## ", 1)[0]
                self.assertIn("](delegation.md#bounded-swarms)", body)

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
