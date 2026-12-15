#!/bin/bash
# Air-gapped packaging skeleton for QuantumAgilityTSL
# Evidence-first: produces a self-contained bundle without mandatory network access.

set -euo pipefail

BUNDLE_DIR="airgap-bundle"
mkdir -p "$BUNDLE_DIR"

echo "Collecting Python requirements..."
# pip download -r requirements.txt -d "$BUNDLE_DIR/wheels" || true

echo "Copying application source..."
cp -r . "$BUNDLE_DIR/src" || true

echo "Recording versions..."
echo "scanner and assessment versions should be pinned in reports" > "$BUNDLE_DIR/VERSIONS.txt"

echo "Air-gapped bundle skeleton created in $BUNDLE_DIR"
echo "Review and vendor dependencies before offline use."
