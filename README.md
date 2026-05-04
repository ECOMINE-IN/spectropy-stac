# spectropy-stac

> Static STAC catalog of every product the Spectropy MVP produces. Built once via `pystac`, served from GitHub Pages.

[![Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

## What this is

Per Implementation Plan §6: the frontend reads a static STAC `catalog.json` to populate its layer selector dynamically. No backend, no dynamic API — a build script regenerates the JSON whenever a new product lands on GCS.

## Catalog structure

```
catalog.json (root)
├── collection-sentinel2/
│   └── item-marlagalla-2024.json
├── collection-aster-alteration/
│   └── item-marlagalla.json
├── collection-prisma-unmix/
│   └── item-marlagalla-2024-09-15.json
├── collection-magnetic/
│   └── item-marlagalla-rtp.json
└── collection-prospectivity/
    └── item-marlagalla-baseline.json
```

Each item references the GCS-hosted COG via the `assets` block per the STAC raster + EO extensions.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spectropy_stac.build_catalog --out catalog/
```

## Deployment

GitHub Actions builds and pushes the generated catalog to the `gh-pages` branch. The frontend fetches:

```
https://spectropy-space.github.io/spectropy-stac/catalog.json
```

## Project layout

```
src/spectropy_stac/
├── __init__.py
├── build_catalog.py
└── extensions.py
catalog/                 # generated, committed for gh-pages
└── catalog.json
.github/workflows/build.yml
```

## Contact

Spectropy · enquiry@spectropy.space
