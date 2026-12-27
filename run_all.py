"""Run all notebooks in order. In a terminal, in this folder:  python run_all.py"""
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

os.environ["PYDEVD_DISABLE_FILE_VALIDATION"] = "1"
folder = Path(__file__).resolve().parent / "notebooks"
if sys.platform == "win32":
    import asyncio
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
done = folder.parent / "outputs" / "notebooks"      # executed copies; the originals stay without outputs
done.mkdir(parents=True, exist_ok=True)
for path in sorted(folder.glob("0*.ipynb")):
    print("Running", path.name, "...", flush=True)
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=1800, kernel_name="python3", resources={"metadata": {"path": str(folder)}}).execute()
    nbformat.write(nb, done / path.name)
print((folder.parent / "outputs" / "check_result.csv").read_text(encoding="utf-8-sig"))
