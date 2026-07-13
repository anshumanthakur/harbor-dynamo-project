#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier
: > /logs/verifier/ctrf.json

pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  printf '1.0\n' > /logs/verifier/reward.txt
else
  printf '0.0\n' > /logs/verifier/reward.txt
fi

exit "$status"
