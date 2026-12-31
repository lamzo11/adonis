
#!/usr/bin/env bash

set -euo pipefail

# Locate the Adonis project root
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Load environment variables only inside this script
set -a
source "$PROJECT_ROOT/.env"
set +a

# Make sure the API token exists
if [[ -z "${ADONIS_API_TOKEN:-}" ]]; then
    echo "Error: ADONIS_API_TOKEN is not configured." >&2
    exit 1
fi

# Send the request without putting the token in curl's arguments
curl --config <(printf 'header = "Authorization: Bearer %s"\n' "$ADONIS_API_TOKEN") "$@"
