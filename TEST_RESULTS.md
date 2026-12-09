# Test results — The One-Sentence Debugging Rule

Bounty slug: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`.
Gate: `/output/entry.txt` is UTF-8 text of 1-200 characters, not only
white space; the brief additionally requires one sentence.

## Winner (provisional, pending Reviewer tournament over CANDIDATES.md)

> When a check turns green after a silent failure, force it red once — break the input, quote the failure it prints, restore it — or a mock or cache may still be lying to you.

- 173 characters, 177 UTF-8 bytes (two em dashes), one line, one
  sentence (single terminal period, no `!` or `?`).
- Why: targets the named trap of a failure returning success; gives a
  same-day move sequence (break the input, quote the failure it
  prints, restore it) instead of vague urging; applies to developers
  and AI coding agents; compresses to a mid-debug phrase, "force it
  red once". Picked for distinctiveness/leverage among >=9/12 passers,
  not rubric-max safety. Pool: 46 candidates in CANDIDATES.md, all
  one sentence, <=200 chars, rubric-scored (one-liner O-2).

## Runs

- Interpreter: Python 3.13.18 (standalone 3.13), grader-style flags
  `-P -s`, entrypoint `main.py`, output directed via `OUTPUT_DIR` to
  two separate temporary output directories.
- Run 1 and run 2 both exited 0 and wrote `entry.txt`.
- Determinism: the two outputs are byte-identical (`cmp` clean);
  sha256 of each is
  `c0897557816db74cf77813009a2b2c7ee75b86026fac195f1b4d867bd615f557`.
- Gate check on the written file: UTF-8 decodes cleanly, 173 chars
  (within 1-200), non-blank, no newline, exactly one period.
  `main.py` also asserts all of these before writing.
- Hygiene grep over the snapshot files (`main.py`, `CANDIDATES.md`,
  `README.md`, `LICENSE`, `.makefun/owner.json`): no absolute home or
  temp paths, no placeholders, no secrets.
- Deviation from the judged-text template: Python entrypoint
  (`main.py`) instead of the template's TypeScript `main.ts`, the
  known deviation for this loop; output path, file name, and
  no-trailing-newline behavior match the kit gate.
