from pathlib import Path


def load_report_templates(directory="modelosRelatorios"):
    templates_dir = Path(directory)
    return sorted(
        template.name for template in templates_dir.glob("*.docx")
        if template.is_file()
    )
