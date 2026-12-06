#!/usr/bin/env bash
set -euo pipefail
binary="$1"
script="$2"
evidence="$3"
launcher_data="$HOME/.wox/wox-user/plugins/scripts"
mkdir -p "$launcher_data" "$evidence"
cp "$script" "$launcher_data/$(basename "$script")"
openbox >"$HOME/desktop.log" 2>&1 &
window_manager=$!
"$binary" >"$HOME/wox.out" 2>&1 &
app_pid=$!
trap 'kill "$app_pid" "$window_manager" 2>/dev/null || true' EXIT
capture() {
  local uri="$1"
  local needed="$2"
  local proof="$3"
  local window
  timeout 7 "$binary" "$uri" >/dev/null 2>&1 || true
  for _ in $(seq 1 28); do
    window="$(xdotool search --onlyvisible --class 'wox' 2>/dev/null | tail -1 || true)"
    if [ -z "$window" ]; then
      window="$(xdotool search --onlyvisible --name 'Wox' 2>/dev/null | tail -1 || true)"
    fi
    if [ -n "$window" ] && import -window "$window" "$proof" 2>/dev/null; then
      if tesseract "$proof" stdout --psm 6 2>/dev/null | grep -Eiq "$needed"; then
        echo "Wox showed: $needed"
        return 0
      fi
    fi
    sleep 0.5
  done
  grep -iE 'plugin.*(giky|error)|panic:|fatal:|native dependency' "$HOME/wox.out" | tail -15 || true
  xwininfo -root -tree | head -35 || true
  return 1
}
sleep 6
capture 'wox://query?q=gq%20second%2012%200.28%205%202' '7 complete outputs' "$evidence/wox-giky-quote.png"
capture 'wox://query?q=gq%20output%2012%200%202' 'Check quote inputs' "$HOME/error-probe.png"
echo 'Wox 2.5.1 rendered the installed standalone script under X11 with both a quote result and an input correction.'
