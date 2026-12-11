#!/bin/bash
# Move the live Agent Pro board into its project folder and onto the new code (AB-155).
# Usage: switch-over.sh CHECKOUT [--port N --label L]      Run once, after the repo split is merged.
# Undo:  CHECKOUT/host/setup/macos/host-setup rollback     (the old path keeps working: it becomes a link)
set -euo pipefail
CO="$(cd "$1" && pwd)"; shift; LABEL=dev.dashboard.agent-board; PORT=3030
while [ $# -gt 0 ]; do case "$1" in --port) PORT="$2";; --label) LABEL="$2";; *) exit 2;; esac; shift 2; done
W="$HOME/Dashboard-Workspace"; OLD="$W/board/agent-board"; NEW="$W/projects/agent-pro/board"; DB="$W/projects/platform.db"
H="$CO/host/setup/macos/host-setup"; PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
die() { echo "switch-over: $*" >&2; exit 1; }

[ -x "$H" ] || die "no host-setup in $CO: is the split merged there?"
[ -f "$PLIST" ] || die "no service file: $PLIST"
[ -f "$OLD/board.db" ] && [ ! -L "$OLD" ] || die "$OLD has no board, or was already moved"
[ ! -e "$NEW" ] || die "$NEW already exists"
! pgrep -f "scrum-master-pilot|advanced-ai-agent --watch" >/dev/null || die "agents are running: stop them first"
"$CO/host/setup/macos/host-setup" status --port "$PORT" | grep -qx running || die "the board is not running on port $PORT"

count() { sqlite3 "file:$1/board.db?mode=ro" "select (select count(*) from tickets)||' '||(select count(*) from comments)||' '||(select count(*) from events)"; }
start_old() { launchctl bootstrap "gui/$(id -u)" "$PLIST" 2>/dev/null || true; }

echo "Stopping the board"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
for _ in $(seq 40); do curl -fs -m 2 "http://127.0.0.1:$PORT/api/health" >/dev/null 2>&1 || break; sleep 0.5; done
trap 'echo "switch-over: failed; starting the old board again" >&2; [ -L "$OLD" ] || [ -d "$OLD" ] || mv "$NEW" "$OLD"; start_old' ERR
mkdir -p "$W/backups"
sqlite3 "$OLD/board.db" ".backup '$W/backups/before-switch-over-$(date +%Y%m%d-%H%M%S).db'"
BEFORE="$(count "$OLD")"

echo "Moving the board into projects/agent-pro"
mv "$OLD" "$NEW"
ln -s "$NEW" "$OLD"
[ "$(count "$NEW")" = "$BEFORE" ] || { echo "the moved board doesn't match" >&2; false; }
[ -e "$W/projects/agent-pro/code" ] || ln -s "$(sqlite3 "$DB" "select json_extract(record,'\$.code_repo.path') from projects where slug='agent-pro'")" "$W/projects/agent-pro/code"
sqlite3 "$DB" "update projects set record=json_set(record,'\$.board_data','$NEW'), updated=datetime('now') where slug='agent-pro'"

echo "Installing the new version"
"$H" install --project agent-pro --port "$PORT" --label "$LABEL"
trap - ERR
[ "$(count "$NEW")" = "$BEFORE" ] || echo "note: counts changed from $BEFORE to $(count "$NEW") (someone used the board)"
echo "Done: $BEFORE (tickets, comments, events)"
