#!/usr/bin/env bash
# Run `make test` in every companies/*/starter. Exit non-zero if any fails.
set -u
cd "$(dirname "$0")/.."
fail=0; n=0
for d in companies/*/starter; do
  [ -d "$d" ] || continue
  n=$((n+1))
  if (cd "$d" && make test >/dev/null 2>&1); then echo "ok    $d"; else echo "FAIL  $d"; fail=$((fail+1)); fi
done
echo "$n starters, $fail failing"
exit $((fail>0))
