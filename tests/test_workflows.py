import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MANIFEST = json.loads(
    (ROOT / "workflows.json").read_text(encoding="utf-8")
)

class WorkflowTests(unittest.TestCase):

    def test_router_exists(self):
        self.assertTrue(
            (ROOT / "workflow-router/SKILL.md").is_file()
        )

    def test_workflow_count(self):
        self.assertEqual(len(MANIFEST["workflows"]), 7)

    def test_workflow_names_unique(self):
        names = [
            item["name"]
            for item in MANIFEST["workflows"]
        ]
        self.assertEqual(len(names), len(set(names)))

    def test_skill_frontmatter(self):
        names = [MANIFEST["router"]] + [
            item["name"] for item in MANIFEST["workflows"]
        ]

        for name in names:
            with self.subTest(skill=name):
                path = ROOT / name / "SKILL.md"
                self.assertTrue(path.is_file())

                content = path.read_text(encoding="utf-8")

                self.assertTrue(content.startswith("---\n"))
                self.assertRegex(
                    content,
                    rf"(?m)^name: {re.escape(name)}$"
                )
                self.assertRegex(
                    content,
                    r"(?m)^description:"
                )

    def test_required_sections(self):
        for workflow in MANIFEST["workflows"]:
            name = workflow["name"]
            content = (
                ROOT / name / "SKILL.md"
            ).read_text(encoding="utf-8")

            for section in [
                "Workflow Stages",
                "Expected Artifacts",
                "Dependency Resolution",
                "Persistent State",
                "Quality Gates",
                "Failure Recovery",
                "Final Delivery",
            ]:
                with self.subTest(
                    workflow=name,
                    section=section
                ):
                    self.assertIn(section, content)

    def test_stages_have_gates(self):
        for workflow in MANIFEST["workflows"]:
            for stage in workflow["stages"]:
                with self.subTest(
                    workflow=workflow["name"],
                    stage=stage[0]
                ):
                    self.assertEqual(len(stage), 4)
                    self.assertTrue(stage[2].strip())
                    self.assertTrue(stage[3].strip())

    def test_declared_stage_dependencies(self):
        for workflow in MANIFEST["workflows"]:
            declared = set(workflow["skills"])

            for stage in workflow["stages"]:
                if stage[1] is not None:
                    self.assertIn(stage[1], declared)

    def test_router_covers_all_workflows(self):
        router = (
            ROOT / "workflow-router/SKILL.md"
        ).read_text(encoding="utf-8")

        for workflow in MANIFEST["workflows"]:
            self.assertIn(workflow["name"], router)

    def test_workflow_document_gate_counts(self):
        for workflow in MANIFEST["workflows"]:
            content = (
                ROOT / workflow["name"] / "SKILL.md"
            ).read_text(encoding="utf-8")

            self.assertEqual(
                content.count("- Quality gate:"),
                len(workflow["stages"])
            )

if __name__ == "__main__":
    unittest.main(verbosity=2)
