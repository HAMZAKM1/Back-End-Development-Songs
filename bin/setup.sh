#!/usr/bin/env bash
set -e

echo "Setting up Songs service environment..."
if command -v python3 >/dev/null 2>&1; then
  python3 -m pip install --upgrade pip >/dev/null 2>&1 || true
  if [ -f requirements.txt ]; then
    pip install -r requirements.txt
  fi
fi

echo "Setup complete."
echo "Exercise 6: Songs - Install MongoDB on OpenShift"
echo "Exercise 8: Songs - Deploy to OpenShift"
