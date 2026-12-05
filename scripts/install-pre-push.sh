#!/usr/bin/env bash
# Install a pre-push gitleaks gate in the current repository.
# It preserves an existing pre-push hook as pre-push.local and chains it.
set -euo pipefail

if ! command -v gitleaks >/dev/null 2>&1; then
  echo "gitleaks is required: https://github.com/gitleaks/gitleaks" >&2
  exit 1
fi

hookdir=$(git rev-parse --git-path hooks)
mkdir -p "$hookdir"
if [ -f "$hookdir/pre-push" ] && [ ! -f "$hookdir/pre-push.local" ]; then
  mv "$hookdir/pre-push" "$hookdir/pre-push.local"
  echo "preserved existing hook as $hookdir/pre-push.local"
fi

cat > "$hookdir/pre-push" <<'HOOK'
#!/usr/bin/env bash
set -uo pipefail

hookdir=$(git rev-parse --git-path hooks)
if [ -x "$hookdir/pre-push.local" ]; then
  "$hookdir/pre-push.local" "$@" || exit $?
fi

if ! command -v gitleaks >/dev/null 2>&1; then
  echo "gitleaks not installed; skipping pre-push secret scan" >&2
  exit 0
fi

zero=0000000000000000000000000000000000000000
status=0
while read -r local_ref local_sha remote_ref remote_sha; do
  [ "$local_sha" = "$zero" ] && continue
  if [ "$remote_sha" = "$zero" ]; then
    range="$local_sha -1"
  else
    range="$remote_sha..$local_sha"
  fi
  echo "gitleaks: scanning $range" >&2
  if ! gitleaks detect --source . --log-opts="$range" --redact --no-banner; then
    status=1
  fi
done
exit "$status"
HOOK
chmod +x "$hookdir/pre-push"
echo "installed $hookdir/pre-push"
