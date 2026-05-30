#!/usr/bin/env bash
# Results Ingestion Driver
# Wrapper for src/tools/ingest.py

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }

# Show usage if no arguments
if [[ $# -eq 0 ]]; then
    echo "Usage: $0 --source PATH_TO_JSON"
    echo ""
    echo "Examples:"
    echo "  $0 --source reports/data/experiment-20260528.json"
    echo "  $0 --source outputs/exps/my-exp/metrics/results.json"
    exit 1
fi

# Run ingest.py from project root
cd "$PROJECT_ROOT"

log_info "Ingesting results to wiki..."
python3 src/tools/ingest.py "$@"

log_info "✓ Results ingested to wiki"
log_info "  Check wiki/index.md for updated results"
