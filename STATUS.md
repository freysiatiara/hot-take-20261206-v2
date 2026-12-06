# STATUS — hot-take-20261206-v2

## Entry (101 chars, one sentence, gate 1–199 chars)
Trusting an agent's tests is like letting the student mark their own exam and then framing the grade.

## Live facts (verified 2026-12-06 ~18:52 WIB)
- Bounty: Hot Take, slug `u-pucuys-hot-take-adf310bb`, free (entryFeeUsd null), status open, acceptingSubmissions true.
- Deadline: 2026-12-07T03:00:00Z (10:00 WIB 7 Des 2026). Rounds: 3 (R1 judged 2026-12-06T11:07:55Z, R2 cutoff 2026-12-06T19:02:27Z, R3 = final at deadline).
- Standing v1: 01a24971-d3aa-7281-8827-abb2a6a5b888, R1 #1374/1861, score 0.434898 (434898 micro). Paid top 2 ($1.18 / $0.82) — v1 is NOT in the paid zone (rule 3 clear).
- Field at check: 1861 judged in R1, 2001 submissions total.

## Local scores per dimension (judge criteria, 1–5, in RULES order)
Winner #10: controversial-unhedged 5, specific 4, defensibly true 5, tight 4, memorable 5 = 23/25.
Standing v1: 4,4,5,4,4 = 21/25.
Best other candidates: #12 and #14 = 22/25.

## Pairwise result
King-of-the-hill over 15 fresh candidates vs v1 and each other (full table in candidates.txt).
Final: #10 beats v1 (23 vs 21) and beats #12/#14 (23 vs 22) on specificity (agent-written tests = a named practice) and memorability (student-marking-exam image).

## Why this pick
v1 was solid but one-note and plain-imaged. #10 makes a hotter, arguable claim (agent tests are self-grading), stays fully defensible (agents do write tests asserting their own behaviour), and carries the set's most repeatable image. Under adu nasib it is the strongest pairwise winner and goes in as v2.

## Verification
- `python3 -P -s main.py` run twice from a foreign cwd: byte-identical `/output/entry.txt`, 101 chars, chmod 0644.
- Preflight: exit 0 (run after repo create + About set).
