"""Execute the plain Python notebook cells in order without a Jupyter server."""
from pathlib import Path
import json
import os

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    cells=json.loads(Path("growth.ipynb").read_text(encoding="utf8"))["cells"]
    scope={"__name__":"__main__"}
    for cell in cells:
        if cell["cell_type"]=="code":
            exec(compile("".join(cell["source"]),cell["id"],"exec"),scope)
