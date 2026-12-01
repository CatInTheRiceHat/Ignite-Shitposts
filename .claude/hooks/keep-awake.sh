#!/bin/sh
# keep-awake.sh start|touch|stop|watch
# Keeps the Mac awake while Claude is working on a task in this project, or while a render is still running, and lets
# it sleep again afterwards (Elaine, 2026-12-01: keep it awake "when shit is running if not then make it sleep to
# conserve battery"; the display may turn off). Called by the hooks in .claude/settings.local.json:
#   UserPromptSubmit -> start   (a task begins)
#   PreToolUse       -> touch   (Claude is still working, also when a finished render wakes it up again)
#   Stop             -> stop    (Claude says it is done)
# One small file per session in ~/.claude/keep-awake marks a session that is working. A watcher holds the Mac awake
# (caffeinate -ims: no idle sleep, no -d so the screen may go dark) for as long as any mark is fresh or a render runs.
DIR="$HOME/.claude/keep-awake"
RENDERS="Blender -b|render_all.sh|render_demo.sh|render_film.sh"
mkdir -p "$DIR"

busy() {
  [ -n "$(find "$DIR" -type f -mmin -30 2>/dev/null | head -1)" ] && return 0     # a mark older than 30 minutes is a session that died
  pgrep -f "$RENDERS" >/dev/null
}

case "$1" in
  watch)
    while busy; do caffeinate -ims -t 30; done
    ;;
  stop)
    SID=$(jq -r '.session_id // "session"' 2>/dev/null)
    rm -f "$DIR/${SID:-session}"
    ;;
  *)
    SID=$(jq -r '.session_id // "session"' 2>/dev/null)
    touch "$DIR/${SID:-session}"
    if ! pgrep -f "keep-awake.sh watch" >/dev/null; then
      nohup "$0" watch >/dev/null 2>&1 &
    fi
    ;;
esac
exit 0
