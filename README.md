# Container loading utility

**An interactive 2D bin-packing demo: enter a container and package sizes, and a First Fit Decreasing algorithm packs them and shows what didn't fit.**

[![License: MIT](https://img.shields.io/badge/license-MIT-teal.svg)](LICENSE) · [On kevinyy.com](https://www.kevinyy.com/#p-container-loading)

<p align="center"><img src="docs/packing.png" alt="Ten packages packed into a 500 by 500 container, none left over" width="760"></p>

## What it shows
- **The problem:** loading containers by eye wastes space and leaves cargo behind.
- **The approach:** First Fit Decreasing (largest first, each into the first place it fits), a Flask API and a small JavaScript front end.
- **The result:** the example above fits ten packages of mixed sizes into a 500 × 500 container with nothing left over. Eight unit tests cover the packer.

## Run it
```bash
uv venv && uv pip install -r requirements.txt
uv run flask --app app run -p 5055     # http://127.0.0.1:5055
uv run pytest -q
```
Port 5000 is taken by AirPlay on recent macOS, hence 5055. A `Dockerfile` is included.

## How it works
- `packer.py` sorts packages by area and places each at the first free position, row by row.
- `app.py` exposes the packer as JSON; `static/script.js` draws the result.

## Limits and next steps
- **Greedy, not optimal.** First Fit Decreasing is fast and usually good, but it can leave gaps an exact solver would fill.
- **No rotation and no third dimension.** Real containers have both.

MIT licensed. By [Kevin Y](https://www.kevinyy.com/).
