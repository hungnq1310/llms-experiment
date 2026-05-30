#!/usr/bin/env bash
# Experiment Creation Driver
# Wrapper for src/tools/create_exp.py

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

# Colors
GREEN='\033[0;32m'
NC='\033[0m'

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }

# Run create_exp.py from project root
cd "$PROJECT_ROOT"

log_info "Creating experiment: $@"
python3 src/tools/create_exp.py "$@"

EXP_NAME="$1"
log_info "✓ Experiment created successfully"
log_info "  Next steps:"
log_info "    1. Edit outputs/exps/${EXP_NAME}/metrics/config.yaml with your model path"
log_info "    2. Start server: cd outputs/exps/${EXP_NAME} && docker-compose up -d"
log_info "    3. Run evaluation"
log_info "    4. Save results to outputs/exps/${EXP_NAME}/metrics/results.json"
log_info "    5. Ingest to wiki: cp outputs/exps/${EXP_NAME}/metrics/results.json data/ && python3 src/tools/ingest.py --source data/results.json"
