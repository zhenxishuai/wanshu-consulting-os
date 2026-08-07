import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from consulting_os import ROOT, init_project, route  # noqa: E402


class ConsultingOSTest(unittest.TestCase):
    def test_init_creates_control_layer_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            first = init_project(project, "测试项目", "测试客户")
            self.assertEqual(first["PROJECT.md"], "created")
            self.assertTrue((project / "AGENTS.md").exists())
            self.assertIn(str(ROOT), (project / "AGENTS.md").read_text())
            self.assertTrue((project / ".agents/skills/consulting-entry").is_symlink())
            card = project / ".consulting-os/PROJECT.md"
            card.write_text(card.read_text() + "\n用户保留内容\n")
            second = init_project(project, "不应覆盖", "不应覆盖")
            self.assertEqual(second["PROJECT.md"], "kept")
            self.assertIn("用户保留内容", card.read_text())

    def test_existing_agents_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "AGENTS.md").write_text("现有项目规则\n")
            result = init_project(project)
            self.assertEqual((project / "AGENTS.md").read_text(), "现有项目规则\n")
            self.assertEqual(result["AGENTS.md"], "existing-not-modified")
            self.assertTrue((project / ".consulting-os/AGENTS_SNIPPET.md").exists())

    def test_intent_routes_without_changing_project_card(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            init_project(project, "测试项目")
            self.assertEqual(route(project, "整理三场访谈并形成诊断")["stage"], "20_证据与诊断")
            self.assertEqual(route(project, "做CEO汇报PPT")["stage"], "50_汇报与正式交付")
            self.assertEqual(route(project, "继续推进")["stage"], "10_商机与立项")


if __name__ == "__main__":
    unittest.main()
