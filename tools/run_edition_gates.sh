#!/bin/bash
# Desperado — edition gate runner (tranche T2).
#
# Runs every headless gate the edition scaffolding answers to:
#   1. edition registry checks (validator + planted controls)
#   2. edition playthrough, confirm mode, TWICE — each in a
#      fresh user dir; the two runs' check lines are diffed
#      (twin-run determinism)
#   3. edition playthrough, decline mode — the age gate's exit
#      path: process must exit 0 with both markers printed
#   4. the pre-existing full-loop selftest (arena build)
#   5. the pre-existing scroller smoke
#
# Usage: tools/run_edition_gates.sh [godot-binary]
# Exit 0 only if every gate passes.
set -u
cd "$(dirname "$0")/.."
GODOT="${1:-godot}"
FAIL=0
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

run_gate() {
	local name="$1" log="$2"
	shift 2
	if timeout 900 "$@" >"$log" 2>&1; then
		echo "GATE PASS: $name"
	else
		echo "GATE FAIL: $name (log kept at $log)"
		trap - EXIT
		FAIL=1
	fi
}

echo "== import (builds the global class cache on a fresh tree)"
"$GODOT" --headless --import >"$WORK/import.log" 2>&1 || {
	echo "GATE FAIL: import"
	exit 1
}

echo "== edition registry checks"
run_gate "edition checks" "$WORK/checks.log" \
	"$GODOT" --headless --audio-driver Dummy res://tests/edition_checks.tscn
grep "EDITION CHECKS RESULT" "$WORK/checks.log" || true

echo "== edition playthrough (confirm mode) x2, fresh user dirs"
for run in 1 2; do
	mkdir -p "$WORK/user$run"
	XDG_DATA_HOME="$WORK/user$run" run_gate "edition selftest run $run" "$WORK/selftest$run.log" \
		"$GODOT" --headless --audio-driver Dummy res://tests/edition_selftest.tscn
	grep "^EDITION SELFTEST" "$WORK/selftest$run.log" >"$WORK/selftest$run.lines" || true
done
if diff -u "$WORK/selftest1.lines" "$WORK/selftest2.lines" >"$WORK/selftest.diff"; then
	echo "GATE PASS: twin-run determinism (check lines identical)"
else
	echo "GATE FAIL: twin-run determinism (diff at $WORK/selftest.diff)"
	trap - EXIT
	FAIL=1
fi
grep "EDITION SELFTEST RESULT" "$WORK/selftest1.log" || true

echo "== edition playthrough (decline mode), fresh user dir"
mkdir -p "$WORK/user-decline"
XDG_DATA_HOME="$WORK/user-decline" run_gate "edition decline path" "$WORK/decline.log" \
	"$GODOT" --headless --audio-driver Dummy res://tests/edition_selftest.tscn -- --edition-mode=decline
if grep -q "EDITION SELFTEST DECLINE" "$WORK/decline.log" &&
	grep -q "AGE GATE: declined" "$WORK/decline.log"; then
	echo "GATE PASS: decline markers present, clean exit"
else
	echo "GATE FAIL: decline markers missing (log kept at $WORK/decline.log)"
	trap - EXIT
	FAIL=1
fi

echo "== pre-existing full-loop selftest"
run_gate "selftest" "$WORK/selftest.log" \
	"$GODOT" --headless --audio-driver Dummy res://tests/selftest.tscn
grep "SELFTEST RESULT" "$WORK/selftest.log" || true

echo "== pre-existing scroller smoke"
run_gate "smoke" "$WORK/smoke.log" \
	"$GODOT" --headless --path . --script res://tools/smoke.gd
grep "SMOKE RESULT" "$WORK/smoke.log" || true

if [ "$FAIL" -eq 0 ]; then
	echo "EDITION GATES: ALL PASS"
else
	echo "EDITION GATES: FAILURES PRESENT"
fi
exit "$FAIL"
