# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\haqiqa"
git add .
git commit -m "feat: initialize Haqiqa provenance-first OSINT workbench MVP"
gh repo create "Wsh7Ash/haqiqa" --public --source=. --remote=origin --push --description "Arabic-first collaborative OSINT evidence, graph analysis, and publishing workbench."
./scripts/create-roadmap-issues.sh
```
