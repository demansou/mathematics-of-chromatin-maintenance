export PYTHONDONTWRITEBYTECODE=1
.PHONY: check proofs verify board scope cache
board:
	python3 tools/work.py board
scope:
	test -n "$(BASE)"
	python3 tools/work.py check "$(BASE)"
check: board
	python3 -B tools/bmad/spec_lint.py --fail-on-findings _bmad-output/initiative-*
	python3 tools/check.py
	python3 -m unittest discover -s tests -v
cache:
	cd lean && lake exe cache get Mathlib.Basic.Real.Basic Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.Ring
proofs:
	python3 tools/proofs.py
verify: check proofs
