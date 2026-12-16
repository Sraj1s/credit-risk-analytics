#!/bin/bash
set -eu
cd "$(dirname "$0")"
gh auth status --hostname github.com
test "$(gh api user --jq .login)" = Sraj1s || { echo 'Select the Sraj1s account first.'; exit 1; }
gh repo create Sraj1s/credit-risk-analytics --private --source=. --remote=origin --push
