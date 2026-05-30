#!/usr/bin/env bash
# vLLM Auto Benchmarking Driver
# Usage: ./driver.sh <model-path> [options]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }
log_step() { echo -e "${BLUE}[STEP]${NC} $1"; }

# Default values
MODEL_PATH=""
MAX_ITERATIONS=5
CONVERGENCE=0.05
GOAL="balanced"
EXPERIMENT_NAME=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --model)
            MODEL_PATH="$2"
            shift 2
            ;;
        --max-iterations)
            MAX_ITERATIONS="$2"
            shift 2
            ;;
        --convergence)
            CONVERGENCE="$2"
            shift 2
            ;;
        --goal)
            GOAL="$2"
            shift 2
            ;;
        --name)
            EXPERIMENT_NAME="$2"
            shift 2
            ;;
        --help)
            echo "vLLM Auto Benchmarking - LLM-driven automated benchmark tuning"
            echo ""
            echo "Usage: $0 --model <path> [options]"
            echo ""
            echo "Options:"
            echo "  --model PATH           Model path (required)"
            echo "  --max-iterations N    Maximum tuning iterations (default: 5)"
            echo "  --convergence FLOAT    Convergence threshold (default: 0.05)"
            echo "  --goal GOAL            Performance goal: latency|throughput|balanced (default: balanced)"
            echo "  --name NAME            Experiment name (auto-generated if not specified)"
            echo ""
            echo "Examples:"
            echo "  $0 --model /app/models/Qwen3.6-27B-FP8"
            echo "  $0 --model /app/models/llama-3-70b --goal latency --max-iterations 3"
            echo ""
            echo "What it does:"
            echo "  1. Detects available GPU hardware"
            echo "  2. Uses LLM to generate optimized vLLM config"
            echo "  3. Deploys model with generated config"
            echo "  4. Runs performance benchmark"
            echo "  5. Analyzes results and improves config"
            echo "  6. Repeats for N iterations or until converged"
            echo ""
            exit 0
            ;;
        *)
            log_error "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate required arguments
if [[ -z "$MODEL_PATH" ]]; then
    log_error "Missing required argument: --model"
    echo "Use --help for usage information"
    exit 1
fi

# Check if model path exists
if [[ ! -d "$MODEL_PATH" ]] && [[ ! -f "$MODEL_PATH" ]]; then
    log_warn "Model path not found: $MODEL_PATH"
    log_warn "Continuing anyway (might be a container path)..."
fi

# Print configuration
log_info "vLLM Auto Benchmarking"
echo ""
log_step "Configuration:"
echo "  Model: $MODEL_PATH"
echo "  Goal: $GOAL"
echo "  Max iterations: $MAX_ITERATIONS"
echo "  Convergence threshold: $CONVERGENCE"
if [[ -n "$EXPERIMENT_NAME" ]]; then
    echo "  Experiment name: $EXPERIMENT_NAME"
fi
echo ""

# Check prerequisites
log_step "Checking prerequisites..."

# Check Python 3
if ! command -v python3 &> /dev/null; then
    log_error "python3 not found"
    exit 1
fi

# Check required Python packages
log_info "Checking Python packages..."
python3 -c "import yaml, openai" 2>/dev/null || {
    log_warn "Required Python packages missing. Installing..."
    pip install pyyaml openai
}

# Check nvidia-smi
if command -v nvidia-smi &> /dev/null; then
    log_info "GPU detected:"
    nvidia-smi --query-gpu=name,memory.total --format=csv,noheader | head -1
else
    log_warn "nvidia-smi not found - GPU detection may fail"
fi

echo ""
log_step "Starting automated benchmark..."
echo ""

# Build command
CMD="python3 src/tools/auto_bench.py --model $MODEL_PATH"
CMD="$CMD --max-iterations $MAX_ITERATIONS"
CMD="$CMD --convergence $CONVERGENCE"
CMD="$CMD --goal $GOAL"

if [[ -n "$EXPERIMENT_NAME" ]]; then
    CMD="$CMD --name $EXPERIMENT_NAME"
fi

# Run auto bench
if $CMD; then
    echo ""
    log_info "✓ Auto benchmark completed successfully!"
    echo ""
    log_info "Next steps:"
    echo "  - View results in: outputs/exps/<experiment-name>/metrics/results.json"
    echo "  - Ingest to wiki: ./skills/vllm-ingest/driver.sh --source outputs/exps/<experiment-name>/metrics/results.json"
    exit 0
else
    echo ""
    log_error "Auto benchmark failed"
    exit 1
fi
