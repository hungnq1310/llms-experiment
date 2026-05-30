#!/usr/bin/env bash
# vLLM Deployment Driver
# Usage: ./driver.sh [--config PATH] [--model PATH] [--port PORT]

set -e

# Default values
SERVER_URL="http://localhost:8585"
TIMEOUT=300
DOCKER_COMPOSE_FILE="docker-compose.yaml"
MODEL_PATH=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse arguments
CONFIG_FILE=""
CUSTOM_PORT=""
MODEL_PATH=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --model)
            MODEL_PATH="$2"
            shift 2
            ;;
        --port)
            CUSTOM_PORT="$2"
            shift 2
            ;;
        --help)
            echo "Usage: $0 [--config PATH] [--model PATH] [--port PORT]"
            echo ""
            echo "Options:"
            echo "  --config PATH    Use specific config file"
            echo "  --model PATH     Model path (e.g., models/llama-3-70b, models/qwen)"
            echo "  --port PORT      Custom port (default: 8585)"
            echo ""
            echo "Examples:"
            echo "  $0 --config configs/my-config.yaml --model models/llama-3-70b"
            echo "  $0 --config outputs/exps/my-run/metrics/config.yaml"
            echo "  $0 --model models/mistral-7b"
            exit 0
            ;;
        *)
            log_error "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate config file if specified
if [[ -n "$CONFIG_FILE" ]]; then
    if [[ ! -f "$CONFIG_FILE" ]]; then
        log_error "Config file not found: $CONFIG_FILE"
        exit 1
    fi
    log_info "Using config: $CONFIG_FILE"
else
    log_info "No config specified, using docker-compose.yaml defaults"
fi

# Update docker-compose.yaml if config file or model path provided
if [[ -n "$CONFIG_FILE" ]] || [[ -n "$MODEL_PATH" ]]; then
    log_info "Updating docker-compose.yaml..."

    # Backup current docker-compose.yaml
    cp "$DOCKER_COMPOSE_FILE" "${DOCKER_COMPOSE_FILE}.backup"

    # Update model path if specified
    if [[ -n "$MODEL_PATH" ]]; then
        log_info "Setting model path: $MODEL_PATH"
        # Update --model or --model-name in command
        if grep -q "\\-\\-model" "$DOCKER_COMPOSE_FILE"; then
            sed -i "s|--model [^ ]*|--model $MODEL_PATH|" "$DOCKER_COMPOSE_FILE"
        else
            # Add --model to command
            sed -i "/served-model-name/a\\      --model $MODEL_PATH" "$DOCKER_COMPOSE_FILE"
        fi
    fi

    # Update config file if specified
    if [[ -n "$CONFIG_FILE" ]]; then
        # Get the directory of the config file for volume mounting
        CONFIG_DIR=$(dirname "$CONFIG_FILE")

        # Check if config volume is already mounted
        if ! grep -q "$CONFIG_DIR:/app/configs" "$DOCKER_COMPOSE_FILE"; then
            # Add configs volume to volumes section
            sed -i "/volumes:/a\\      - $CONFIG_DIR:/app/configs" "$DOCKER_COMPOSE_FILE"
        fi

        # Update command to use config file
        if [[ -f "$CONFIG_FILE" ]]; then
            # Extract just the filename for the container path
            CONFIG_FILENAME=$(basename "$CONFIG_FILE")

            # Replace or add --config in command
            if grep -q "--config" "$DOCKER_COMPOSE_FILE"; then
                sed -i "s|--config [^ ]*|--config /app/configs/$CONFIG_FILENAME|" "$DOCKER_COMPOSE_FILE"
            else
                # Add --config to command (after --model line)
                sed -i "/--served-model-name/a\\      --config /app/configs/$CONFIG_FILENAME" "$DOCKER_COMPOSE_FILE"
            fi
        fi
    fi
fi

# Stop existing container
log_info "Stopping existing container..."
docker compose down 2>/dev/null || true

# Start new container
log_info "Starting new container..."
docker compose up -d

# Wait for server to be ready
log_info "Waiting for server to be ready (timeout: ${TIMEOUT}s)..."
elapsed=0
while [[ $elapsed -lt $TIMEOUT ]]; do
    if curl -s "$SERVER_URL/v1/models" >/dev/null 2>&1; then
        log_info "✓ Server is ready!"
        break
    fi
    echo -n "."
    sleep 2
    ((elapsed += 2))
done

if [[ $elapsed -ge $TIMEOUT ]]; then
    log_error "Server did not become ready within ${TIMEOUT}s"
    log_info "Check logs with: docker compose logs"
    exit 1
fi

# Verify health and show model info
log_info "Fetching model info..."
MODEL_INFO=$(curl -s "$SERVER_URL/v1/models")
echo "$MODEL_INFO" | python3 -m json.tool 2>/dev/null || echo "$MODEL_INFO"

# Extract model name
MODEL_ID=$(echo "$MODEL_INFO" | python3 -c "import sys, json; print(json.load(sys.stdin)['data'][0]['id'])" 2>/dev/null || echo "unknown")

log_info "✓ Deployment successful!"
log_info "  Server: $SERVER_URL"
log_info "  Model: $MODEL_ID"
log_info "  Config: ${CONFIG_FILE:-default}"
echo ""
log_info "To run benchmark:"
echo "  python3 src/scripts/vllm_bench.py --server $SERVER_URL --stream --runs 10"
