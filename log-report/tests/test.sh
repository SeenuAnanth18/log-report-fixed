#!/bin/bash
# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile), so no network access is needed at verify time.
set -u

mkdir -p /logs/verifier

pytest /tests/test_outputs.py --ctrf=/logs/verifier/ctrf.json -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
