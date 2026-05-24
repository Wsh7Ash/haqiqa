#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/haqiqa"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/haqiqa" --title "Registry-adapter governance framework" --label "roadmap" --body "Scope: implement Registry-adapter governance framework for Haqiqa. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/haqiqa" --title "Arabic dialect NER evaluation" --label "roadmap" --body "Scope: implement Arabic dialect NER evaluation for Haqiqa. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/haqiqa" --title "source archive format" --label "roadmap" --body "Scope: implement source archive format for Haqiqa. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/haqiqa" --title "collaborative annotation" --label "roadmap" --body "Scope: implement collaborative annotation for Haqiqa. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/haqiqa" --title "public evidence microsite" --label "roadmap" --body "Scope: implement public evidence microsite for Haqiqa. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
