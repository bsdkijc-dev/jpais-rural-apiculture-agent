#!/usr/bin/env bash
set -euo pipefail

# Run from inside the jpais-rural-apiculture-agent directory on a machine
# where git, gh (authenticated as bsdkijc-dev), and kaggle (authenticated as judicialcollege) are configured.

REPO_NAME="jpais-rural-apiculture-agent"
GITHUB_USER="bsdkijc-dev"

echo "1. Initializing Git repository and committing..."
git init -b main
git config user.name "Cecep Mustafa"
git config user.email "cecepmustafa97@gmail.com"
git add .
git commit -m "feat(agent-69): CARYE-SBHP-NPEAEA v1.0 complete synthetic prototype & QA suite"

echo "2. Creating GitHub repository and pushing..."
gh repo create "${GITHUB_USER}/${REPO_NAME}" --public --source=. --remote=origin --push

echo "3. Enabling GitHub Pages from /site on main branch..."
gh api -X POST "repos/${GITHUB_USER}/${REPO_NAME}/pages" \
  -f "source[branch]=main" -f "source[path]=/site" || \
gh api -X PUT "repos/${GITHUB_USER}/${REPO_NAME}/pages" \
  -f "source[branch]=main" -f "source[path]=/site"

echo "4. Creating Kaggle dataset (private by default)..."
kaggle datasets create -p data/synthetic --dir-mode zip

echo "Done! Verify GitHub Pages at https://${GITHUB_USER}.github.io/${REPO_NAME}/"
