# Test results — The One-Sentence Debugging Rule

Bounty: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`.
The gate reads `entry.txt` from the output directory and wants
UTF-8 text between 1 and 200 characters, not just white space.
The brief narrows that further: exactly one sentence.

## The sentence that shipped

> When a check turns green after a silent failure, force it red once — break the input, quote the failure it prints, restore it — or a mock or cache may still be lying to you.

Shape of it: 173 characters (177 bytes once encoded as UTF-8,
because the two em dashes take three bytes each), a single
line, and a single sentence — one full stop, right at the end,
with no exclamation or question marks anywhere.

## Why this one won

The brief's trap is a failure that comes back dressed as
success. Plenty of candidate rules said some version of "don't
trust a green check", but advice you cannot act on in the next
minute is decoration. This sentence earns its place because:

- It names the exact moment to act: a check turning green
  right after something failed silently.
- It hands over a move sequence instead of a mood — break the
  input on purpose, quote the failure it prints, then restore
  it. Each step is something you can do today, in order.
- It explains what the ritual protects against: a mock or a
  cache still answering on behalf of the real code.
- It works for a human at a keyboard and for an AI coding
  agent reading test output, which is the audience here.
- It compresses to a phrase you can mutter mid-debug:
  "force it red once".

Selection note: the pool held 46 candidates, every one a
single sentence under the character cap and scored against
the one-liner rubric. Among the entries clearing the quality
bar, this was picked for distinctiveness and leverage rather
than for being the safest rubric-maximiser.

## How it was tested

Interpreter: standalone Python 3.13.18, launched grader-style
with the `-P -s` flags and `main.py` as the entrypoint. The
output directory was pointed at two separate temporary
folders via the `OUTPUT_DIR` environment variable, one run
per folder.

- Both runs exited with status 0 and produced `entry.txt`.
- Determinism: comparing the two outputs byte for byte shows
  no difference. Each file hashes to the same SHA-256:
  `c0897557816db74cf77813009a2b2c7ee75b86026fac195f1b4d867bd615f557`.
- Gate check on the written file: it decodes as UTF-8, holds
  173 characters (inside the 1-200 window), is not blank,
  contains no newline, and carries exactly one full stop.
  There is no trailing newline after the sentence.
- The program re-checks all of that itself before writing, so
  a future edit that breaks the gate fails loudly at runtime
  instead of shipping a rejected entry. Feeding the checker
  bad inputs confirms it bites: padded text, double spaces,
  a missing full stop, two sentences, 201 characters, and
  pure white space are each rejected with a specific message,
  while the shipped sentence passes.
- Hygiene sweep across the snapshot files (`main.py`,
  `CANDIDATES.md`, `README.md`, `LICENSE`, and the owner
  metadata): no machine-specific paths, no placeholder text,
  nothing that looks like a secret.

One known deviation from the kit template: the entrypoint is
Python (`main.py`) where the template ships TypeScript. The
output file name, its location rule, and the
no-trailing-newline behaviour all match what the gate reads.
