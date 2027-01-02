import subprocess
from pathlib import Path


def on_page_context(context, page, config, nav):
    """Expose the date the page's source file was first committed."""
    src = Path(page.file.abs_src_path)
    dates = subprocess.run(
        ["git", "log", "--follow", "--diff-filter=A", "--format=%as", "--", src.name],
        cwd=src.parent, capture_output=True, text=True, check=True,
    ).stdout.split()
    context["created_date"] = dates[-1] if dates else None
    return context
