"""Package-boundary checks, not evidence of conversational quality."""
import importlib.util
import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("export_chat", ROOT / "scripts/export_chat.py")
exporter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exporter)


class ExportTests(unittest.TestCase):
    def test_isolated_export_has_no_supplier_or_private_resources(self):
        with tempfile.TemporaryDirectory() as folder:
            isolated = Path(folder)
            for name in exporter.CHAT_FILES + ("LICENSE",):
                target = isolated / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, target)
            (isolated / "references/private-rules.md").write_text("PRIVATE-SENTINEL-3289")
            previous = exporter.ROOT
            try:
                exporter.ROOT = isolated
                result = exporter.render()
            finally:
                exporter.ROOT = previous
            self.assertNotIn("PRIVATE-SENTINEL-3289", result)
            self.assertIn("MIT License", result)
            self.assertEqual(len(re.findall(r"## Source:", result)), 7)
            self.assertNotRegex(result, r"\]\((?:\.\./)?(?:references|schemas|examples|templates)/")
            for name in exporter.CHAT_FILES:
                self.assertNotIn("supplier-", name)
                self.assertNotIn("draft-quote", name)
                self.assertNotIn("pricing", name)
            self.assertFalse((isolated / "schemas").exists())


if __name__ == "__main__":
    unittest.main()
