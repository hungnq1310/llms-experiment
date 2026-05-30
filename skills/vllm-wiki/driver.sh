#!/usr/bin/env bash
# Wiki Query Driver
# Wrapper for src/tools/query.py

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }

# Run query.py from project root
cd "$PROJECT_ROOT"

if [[ ! -f "src/tools/query.py" ]]; then
    log_warn "src/tools/query.py not found"
    log_info "Alternative: Read wiki directly"
    log_info "  Wiki index: wiki/index.md"
    log_info "  Benchmark results: wiki/benchmark-results/"
    exit 1
fi

log_info "Querying wiki..."
python3 src/tools/query.py "$@"

log_info "✓ Query complete"
