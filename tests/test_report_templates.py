import tempfile
import unittest
from pathlib import Path

from models.report_templates import load_report_templates


class ReportTemplateDiscoveryTests(unittest.TestCase):
    def test_discovers_all_docx_templates_in_sorted_order(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            templates_dir = Path(temp_dir)
            (templates_dir / "_RelatorioTemplateDigitalFemCid43.docx").touch()
            (templates_dir / "_RelatorioTemplateDigitalFem.docx").touch()
            (templates_dir / "ignore.txt").touch()
            (templates_dir / "folder.docx").mkdir()

            self.assertEqual(
                load_report_templates(templates_dir),
                [
                    "_RelatorioTemplateDigitalFem.docx",
                    "_RelatorioTemplateDigitalFemCid43.docx",
                ],
            )

    def test_missing_template_directory_returns_no_templates(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_dir = Path(temp_dir) / "missing"

            self.assertEqual(load_report_templates(missing_dir), [])


if __name__ == "__main__":
    unittest.main()
