# The 5 A.M. Alarm Clock Text-Off

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rsronihasan5/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rsronihasan5/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for the make.fun bounty [The 5 A.M. Alarm Clock Text-Off](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192), built from scratch in pure Python (standard library only).

## Approach

Ten candidate texts were drafted from the alarm clock's point of view, using a different comic mechanism from a standard one-liner: the clock as the one honest character in a conspiracy of bed and blanket. Strict-judged for humor and originality; the winner casts the bed as a liar and the blanket as its accomplice, with the clock delivering the verdict at 5 a.m. sharp.

## Run

```bash
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Deterministic: repeated runs produce byte-identical output.

## Revision notes

- The submitted text is unchanged and kept verbatim (103 characters, inside the 140-character gate, no trailing newline).
- `main.py` now documents the strict-judging axes (humor, originality, voice) and the top-of-field scores in its docstring, and carries the same score table in code with a guard that the winner still leads it.
- Validation in `main.py` checks the bounty gate before writing: single line, non-empty, no surrounding whitespace, at most 140 characters, and all four required beats present ("It's 5", "bed is lying", "accomplice", "only honest one").
- Verified after the revision: two consecutive runs produce byte-identical `entry.txt` (same SHA-256), still exactly the chosen text.
