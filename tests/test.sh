#!/bin/bash
set +e

mkdir -p /logs/verifier
rm -rf -- /logs/verifier/reward.txt /logs/verifier/ctrf.json
printf '0\n' > /logs/verifier/reward.txt

PYTEST_ADDOPTS= PYTEST_PLUGINS= \
python3 -I -m pytest \
  -c /dev/null \
  --rootdir=/tests \
  --ctrf /logs/verifier/ctrf.json \
  /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  printf '1\n' > /logs/verifier/reward.txt
fi

exit 0
