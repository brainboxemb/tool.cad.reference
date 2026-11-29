"""Enforce owned Python packages and prevent a hidden reverse dependency."""
import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
ALLOWED = {
    "solidcraft": set(), "mitcad": set(),
    "comparison": {"solidcraft"},
    "reference": {"solidcraft", "mitcad", "comparison"},
    "publication": set(),
    "pages": {"publication"},
}
PACKAGES = {("cad_reference" if k == "reference" else "cad_reference_" + k): k for k in ALLOWED}


class ModuleOwnershipTests(unittest.TestCase):
    def test_owned_packages_and_import_direction(self):
        for name in ("scripts", "cad_reference", "tests"):
            self.assertFalse(any((ROOT / name).glob("*.py")), name)
        for owner, allowed in ALLOWED.items():
            base = ROOT / "modules" / owner
            self.assertTrue((base / "pyproject.toml").is_file())
            self.assertTrue(any((base / "tests").glob("test_*.py")))
            for file in (base / "src").rglob("*.py"):
                source = file.read_text(encoding="utf-8")
                if owner in {"reference", "comparison", "solidcraft", "mitcad"}:
                    self.assertNotIn("referenceBody", source)
                    self.assertNotIn("from html import", source)
                for node in ast.walk(ast.parse(source)):
                    imports = ([alias.name for alias in node.names] if isinstance(node, ast.Import)
                               else [node.module] if isinstance(node, ast.ImportFrom) and node.level == 0 else [])
                    for module in imports:
                        target = PACKAGES.get((module or "").split(".")[0])
                        if target and target != owner:
                            self.assertIn(target, allowed, str(file))
