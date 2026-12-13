#!/usr/bin/env bash
# Apply GitHub-side discovery settings. Run after: gh auth login
set -euo pipefail

REPO="chavansrikar/vibe-coding-tools"

# Note: --add-topic is additive, so existing topics are preserved.
# Set --homepage only after GitHub Pages is enabled for /docs.
gh repo edit "$REPO" \
  --description "210 free AI tools for vibe coding — prompt-to-app builders, agents, editors, local models, hosting. Guides, limits, examples." \
  --add-topic "vibe-coding" \
  --add-topic "ai-tools" \
  --add-topic "free-ai-tools" \
  --add-topic "ai-coding" \
  --add-topic "cursor" \
  --add-topic "bolt-new" \
  --add-topic "lovable" \
  --add-topic "github-copilot" \
  --add-topic "n8n" \
  --add-topic "ollama" \
  --add-topic "no-code" \
  --add-topic "low-code" \
  --add-topic "ai-agents" \
  --add-topic "prompt-engineering" \
  --add-topic "awesome-list"

echo "Done. Verify with: gh repo view $REPO --json description,repositoryTopics"
