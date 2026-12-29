from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.core.exporters.org_summary_exporter import (  # noqa: E402
    build_catalog_index,
    build_org_summary,
    export_catalog_index,
    export_org_summary,
    grade_from_score,
    normalize_slug,
)

__all__ = [
    "build_catalog_index",
    "build_org_summary",
    "export_catalog_index",
    "export_org_summary",
    "grade_from_score",
    "normalize_slug",
]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pre-compute orgs-summary.json and catalog-index.json for Astro portal"
    )
    parser.add_argument("--exports-dir", default="exports/latest", help="Path to exports/latest")
    parser.add_argument(
        "--output",
        default="exports/latest/orgs-summary.json",
        help="Output org summary JSON file path",
    )
    parser.add_argument(
        "--catalog-output",
        default=None,
        help="Output catalog-index.json path (defaults to <exports-dir>/catalog-index.json)",
    )
    args = parser.parse_args()
    exports_dir = Path(args.exports_dir)
    out_path, summary = export_org_summary(exports_dir, Path(args.output))
    catalog_target = (
        Path(args.catalog_output)
        if args.catalog_output is not None
        else (exports_dir / "catalog-index.json")
    )
    cat_path, catalog_idx = export_catalog_index(exports_dir, catalog_target)
    print(f"Generated {out_path} ({len(summary)} orgs)")
    print(f"Generated {cat_path} ({catalog_idx['repo_count']} repos)")


if __name__ == "__main__":
    main()
