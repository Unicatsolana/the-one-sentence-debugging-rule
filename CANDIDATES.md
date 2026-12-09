# Candidates — The One-Sentence Debugging Rule

Bounty slug: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`. Gate: UTF-8, 1-200 characters, one sentence.
Pool: 46 angle-diverse candidates, each one sentence and
<=200 chars (char counts verified by script). Rubric: one-liner O-2,
six rows scored 0-2 (fit / surprise / specificity / economy /
no-cliche / voice), total /12. Gate >=9/12; selection among passers
is distinctiveness-first (LOOP.md section 23), not rubric-max.
Shapes include verification-evidence (before/after + quoted artifact
or command output + fallback) and concrete-scene (specific object,
action, moment). No abstract/meta, generic-no-scene, or
confession-only shapes. Numbered for the Reviewer pairwise tournament.

1. [silent-failure / verification-evidence] (173 chars, rubric 2/2/2/2/2/2 = 12/12) **<- provisional winner**
   When a check turns green after a silent failure, force it red once — break the input, quote the failure it prints, restore it — or a mock or cache may still be lying to you.
2. [agent wrong-file / verification-evidence] (158 chars, rubric 2/2/2/2/2/1 = 11/12)
   Before you or your agent edits a second file for one bug, quote the failing assertion and the line that produced it, or you are fixing a symptom you invented.
3. [cache stale success / concrete-scene] (173 chars, rubric 2/1/2/2/2/2 = 11/12)
   When prod returns 200 but users see stale data, curl the origin past the cache and compare its ETag with the edge, because matching status with a mismatched body is the bug.
4. [race hidden by logging / concrete-scene] (153 chars, rubric 2/2/2/2/1/2 = 11/12)
   If the bug vanishes when you add a log, print the thread id, timestamp, and lock holder at entry instead, because the log just slowed a race into hiding.
5. [retry masking root cause] (164 chars, rubric 2/2/2/1/2/2 = 11/12)
   When retries make an error disappear, disable them and fix the first failure they swallowed, since every retry after that is just the root cause wearing a disguise.
6. [mock lies / verification-evidence] (171 chars, rubric 2/1/2/2/2/1 = 10/12)
   If a test passes against a mock, run that one case once against the real dependency and diff the raw response, because the mock may be agreeing with your wrong assumption.
7. [timezone drift / concrete-scene] (162 chars, rubric 2/1/2/2/2/1 = 10/12)
   When times are off by hours only in prod, print the epoch seconds and UTC offset on both sides of the boundary, since formatted local times hide which clock lied.
8. [environment drift / verification-evidence] (174 chars, rubric 2/1/2/2/1/1 = 9/12)
   When it works on your machine, diff the resolved dependency versions and env values from the failing box before touching code, because drift, not logic, is the usual suspect.
9. [flaky state / concrete-scene] (166 chars, rubric 2/1/2/2/2/1 = 10/12)
   For a flaky test, freeze the clock, seed the random source, and log that seed on failure, so the next red run replays the exact world that broke instead of a new one.
10. [wrong assumption at boundary] (184 chars, rubric 2/2/2/1/2/1 = 10/12)
   When the value cannot possibly be null, print the raw payload at the boundary where it enters, because the bug lives in the gap between the contract you imagined and the bytes you got.
11. [bisect with scripted verdict] (173 chars, rubric 2/1/2/2/1/1 = 9/12)
   When a regression has no obvious culprit, script the failing check to exit nonzero and let git bisect run it, because twenty manual guesses lose to seven automatic verdicts.
12. [lock held by dead process] (161 chars, rubric 2/1/2/2/2/1 = 10/12)
   When a job hangs on a lock, print the holder pid and check whether that process still exists before waiting, since a dead owner's lock will never release itself.
13. [stale build serving] (174 chars, rubric 2/2/2/2/2/1 = 11/12)
   When your fix is deployed but behavior is unchanged, read the commit SHA the running process reports about itself, because the old build may still be answering every request.
14. [config not loaded / sentinel] (154 chars, rubric 2/2/2/2/2/2 = 12/12)
   When a config change does nothing, set a nonsense sentinel value and watch the app print it at startup, or you are editing a file the process never reads.
15. [silent rollback / before-after counts] (166 chars, rubric 2/2/2/2/2/1 = 11/12)
   When a save returns success but the row is missing, count rows before and after commit in the same session, because a swallowed rollback wears the costume of a write.
16. [swallowed async exception] (164 chars, rubric 2/1/2/2/2/1 = 10/12)
   When an async job silently does nothing, await its promise at the call site and log unhandled rejections once, since a floating promise buries its own error report.
17. [locale drift] (172 chars, rubric 2/2/2/1/2/2 = 11/12)
   When parsing breaks only for some users, print the locale and the raw input bytes beside the parsed value, because a decimal comma can turn one number into another country.
18. [case-sensitive path drift] (168 chars, rubric 2/1/2/2/2/1 = 10/12)
   When an import works on a Mac but dies on Linux, compare the filename's exact case on disk with the import string, since one filesystem forgives what the other refuses.
19. [exit code 137 / OOM kill] (174 chars, rubric 2/2/2/2/2/2 = 12/12)
   When a container restarts with no error in its logs, read its exit code first, because 137 means the kernel killed it for memory while the app was still composing its excuse.
20. [poison queue message] (181 chars, rubric 2/1/2/2/2/1 = 10/12)
   When a queue worker keeps crashing on the same job, log the message id and its redelivery count, then park that one message aside so a single poison payload stops blocking the line.
21. [partial migration] (181 chars, rubric 2/1/2/2/2/1 = 10/12)
   When code expects a column the database swears does not exist, compare the migration version table against the deployed release, because half-applied schema drift mimics a code bug.
22. [rotated secret cached] (180 chars, rubric 2/1/2/2/2/1 = 10/12)
   When auth fails right after a secret rotation, restart one instance and test it alone, since the fleet may be split between workers holding the old key and workers holding the new.
23. [stale JS chunk after deploy] (187 chars, rubric 2/1/2/2/2/1 = 10/12)
   When users hit a blank page after a deploy, fetch the exact hashed chunk filename their HTML requests, because a cached index pointing at deleted assets fails before your code even loads.
24. [test order dependence] (185 chars, rubric 2/1/2/2/2/1 = 10/12)
   When a test fails only in the full suite, run it alone, then run it right after its predecessor with the shuffle seed logged, because shared state leaves fingerprints between neighbors.
25. [shared mutable state across requests] (181 chars, rubric 2/2/2/2/2/1 = 11/12)
   When one user's data leaks into another's response, stamp every log line with the request id and grep two interleaved requests, since a shared global will confess under concurrency.
26. [money as float] (164 chars, rubric 2/1/2/2/2/1 = 10/12)
   When totals drift by a cent, print the amount in integer cents at every hop, because floating point rounds quietly and each rounding looks like somebody else's bug.
27. [null vs missing vs empty] (179 chars, rubric 2/2/2/2/2/1 = 11/12)
   When an API field misbehaves, log whether it arrived missing, null, or empty before defaulting it, since collapsing those three into one value erases the clue that separates them.
28. [agent edits generated file] (168 chars, rubric 2/1/2/2/2/1 = 10/12)
   Before editing a file that keeps reverting, check its header for a generated-by line and fix the generator instead, or your patch will be overwritten by the next build.
29. [agent hallucinated API / verification] (177 chars, rubric 2/2/2/2/2/2 = 12/12)
   When an agent calls an API you do not recognize, grep the installed package for that exact symbol before running anything, because invented methods compile beautifully in prose.
30. [resolved vs declared version] (179 chars, rubric 2/1/2/2/2/1 = 10/12)
   When behavior contradicts the docs, print the version actually resolved at runtime rather than the range in the manifest, since the lockfile, not your intention, is what executed.
31. [webhook raw body signature] (178 chars, rubric 2/2/2/2/2/1 = 11/12)
   When webhook signatures never verify, hash the raw request bytes before any JSON parsing touches them, because re-serialized JSON is a different message wearing the same meaning.
32. [silent truncation / hash each hop] (164 chars, rubric 2/2/2/2/2/2 = 12/12)
   When data arrives shorter than it left, log its length and hash at every hop, because the first hop where the hash changes is the room where the bytes went missing.
33. [200 with empty body] (163 chars, rubric 2/2/2/2/2/2 = 12/12)
   Never trust a 200 alone after a silent failure; assert the one body field the caller actually needs, since an empty success is just a failure that learned manners.
34. [timeout but server completed / retry duplicate] (169 chars, rubric 2/2/2/2/2/1 = 11/12)
   When a request times out, check the server by request id before retrying, because the work may have finished and your retry is about to charge, send, or insert it twice.
35. [connection pool exhaustion under load] (164 chars, rubric 2/1/2/2/2/1 = 10/12)
   When latency spikes only under load, print pool waiters beside query time, since threads queued for a connection look exactly like a slow database from the outside.
36. [last-write-wins race] (170 chars, rubric 2/1/2/2/2/1 = 10/12)
   When updates vanish without errors, add a version column and log the version each writer read, because two writers racing on stale copies will each swear they saved last.
37. [clock skew token expiry] (169 chars, rubric 2/1/2/2/2/1 = 10/12)
   When tokens expire the instant they are issued, compare your clock against the server's Date header, since a few minutes of skew can make fresh credentials look ancient.
38. [DNS stale inside container] (195 chars, rubric 2/1/2/1/2/1 = 9/12)
   When a service name resolves everywhere except inside the container, resolve it from within that container, because the host's answer says nothing about the network the process actually lives in.
39. [CRLF and BOM drift] (182 chars, rubric 2/2/2/2/2/1 = 11/12)
   When a script fails with a phantom command-not-found on Linux, hexdump its first bytes, since a Windows line ending or byte-order mark can hide inside an innocent-looking first line.
40. [pagination cursor duplicates] (171 chars, rubric 2/1/2/2/2/1 = 10/12)
   When a list shows duplicates while scrolling, log the cursor and first id of every page, because an offset over rows inserted mid-scroll quietly repeats the boundary item.
41. [feature flag split fleet] (176 chars, rubric 2/1/2/2/2/1 = 10/12)
   When a bug affects only some users after a rollout, log the flag value and app version on the failing request, since a split fleet makes every reproduction attempt a coin flip.
42. [idempotency key reuse] (187 chars, rubric 2/2/2/2/2/1 = 11/12)
   When a payment succeeds once and then refuses forever, check whether the idempotency key is being reused across attempts, because the server may be faithfully replaying your first answer.
43. [agent fixes symptom in wrong layer] (159 chars, rubric 2/2/2/2/2/2 = 12/12)
   When an agent's third fix touches a third layer, stop and make it name the layer where the bad value was born, or each patch just moves the symptom downstream.
44. [reproduce smaller / shrink input] (169 chars, rubric 2/1/2/2/1/1 = 9/12)
   When a failure needs a huge input, delete half of it repeatedly while it still fails, because the smallest failing case usually names the culprit in its remaining lines.
45. [diff good vs bad run / verification-evidence] (181 chars, rubric 2/1/2/2/2/1 = 10/12)
   When one run passes and the next fails, diff their full logs and environment side by side before reading code, since the first differing line is closer to the cause than any theory.
46. [read-only filesystem in prod] (179 chars, rubric 2/1/2/2/2/1 = 10/12)
   When writes work in staging but vanish in prod, attempt one write and print the mount flags beside the error, because a read-only filesystem fails politely and far from the scene.

## Provisional winner and why

Candidate 1 (173 chars): When a check turns green after a silent failure, force it red once — break the input, quote the failure it prints, restore it — or a mock or cache may still be lying to you.

It targets the brief's named trap of a failure returning success,
hands over a same-day move sequence (break the input, quote the
failure it prints, restore it) instead of vague urging, applies to
developers and AI coding agents alike, and compresses to a phrase
recallable mid-debug: force it red once. It was picked for
distinctiveness and leverage among the >=9/12 passers, not for
rubric-max safety; several other 12/12 candidates (14, 19, 29, 32,
33, 43) are narrower traps, while this one changes what the
debugger does next on almost any silent-failure bug. The Reviewer
tournament over this full pool may replace it.
