"""
Build a static STAC catalog from a list of product COGs on GCS.

Output is a self-contained directory tree of JSON files; the root catalog.json
points at one collection per product type.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import json
import click


SAMPLE_COLLECTIONS = [
    {
        "id": "sentinel2-l2a-marlagalla",
        "title": "Sentinel-2 L2A Composite — Marlagalla",
        "description": "Median composite of cloud-masked Sentinel-2 L2A scenes.",
        "asset_url": "https://storage.googleapis.com/spectropy-mvp/marlagalla_s2_2024.tif",
    },
    {
        "id": "aster-alteration-marlagalla",
        "title": "ASTER Alteration Ratios — Marlagalla",
        "description": "Argillic, phyllic, propylitic, ferric iron ratios.",
        "asset_url": "https://storage.googleapis.com/spectropy-mvp/marlagalla_aster_alt.tif",
    },
    {
        "id": "prospectivity-marlagalla",
        "title": "Prospectivity Heatmap — Marlagalla",
        "description": "LightGBM baseline prospectivity for Li-pegmatite.",
        "asset_url": "https://storage.googleapis.com/spectropy-mvp/marlagalla_prospectivity.tif",
    },
]


def build_minimal_catalog(out_dir: Path) -> None:
    """Write a minimal STAC root catalog.json — replace with full pystac in Week 12."""
    out_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for c in SAMPLE_COLLECTIONS:
        items.append(
            {
                "id": c["id"],
                "collection": c["id"].split("-")[0],
                "title": c["title"],
                "description": c["description"],
                "assetUrl": c["asset_url"],
                "bbox": [76.70, 12.40, 77.05, 12.70],
            }
        )
    catalog = {
        "type": "Catalog",
        "stac_version": "1.0.0",
        "id": "spectropy-mvp",
        "title": "Spectropy MVP Catalog",
        "description": "Static catalog of Spectropy MVP products over the Marlagalla AOI.",
        "generated": datetime.now(timezone.utc).isoformat(),
        "items": items,
    }
    (out_dir / "catalog.json").write_text(json.dumps(catalog, indent=2))


@click.command()
@click.option("--out", "out_dir", default="catalog", type=click.Path(file_okay=False))
def main(out_dir: str) -> None:
    build_minimal_catalog(Path(out_dir))
    click.echo(f"Wrote catalog to {out_dir}/catalog.json")


if __name__ == "__main__":
    main()
