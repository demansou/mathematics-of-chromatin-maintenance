# Contributing

Use Python 3.12, Node 22 or later, Git, Make and Elan. Install the pinned Python dependency with `python3 -m pip install -r requirements-dev.txt`. Run `make cache` once for the Lean dependencies.

1. Clarify the question and alternatives against the [charter](_bmad-output/charter.md), [requirements](_bmad-output/prd.md) and [architecture](_bmad-output/architecture.md). Run `make board`. Each reference combines an initiative name and local epic.ticket number.
2. Select ready work. For new requirements, plan the initiative, epic, requirement and coverage row in the same intake. Use `python3 tools/bmad/tickets.py --no-workspace --project-root . add --help` for the official file store. Follow an existing entry for covers, context, invariants and OKRs. Check dependencies with the upstream next command.
3. Run `python3 tools/work.py start research:5.1 path/to/file` with the actual ready ID and exact paths. Commit the plan with the changes. If requirements or ticket indexes change, include those paths too.
4. Build. Record sources and decisions. Run `make verify`. For atlas UI changes, serve `python3 -m http.server 3089 --bind 127.0.0.1 --directory atlas` and run `python3 tests/browser.py` with Playwright and Chromium at /usr/bin/chromium.
5. Submit `python3 tools/work.py review research:5.1 "Commands, results, limitations and evidence links"` with the actual ID. Run `make scope BASE=origin/main` and check the diff. Each updated plan must list its changed files. A changed plan covers itself.
6. Open a PR identifying the ticket, acceptance criteria, negative findings and outstanding risks. Merge after successful checks. Workflow review is separate from independent scientific validation.

**Done** requires satisfied acceptance criteria, reproducible checks, explicit discrepancies, review evidence, a recorded decision and the merged revision. Document inconclusive spikes as such. If the premise changes, preserve the original and link a new ticket. Respect the [BMAD license](tools/bmad/LICENSE) and source publication licenses.
