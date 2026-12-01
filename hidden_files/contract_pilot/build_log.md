# Build log - contract pilot (Stage 1 build gate, $0 API)

Sequences passing all checks: 12/12

## Per-sequence audit

- P01 (C1 correction (unit)): PASS
- P02 (C1 correction (encoding)): PASS
- P03 (C3 deprecation-with-successor): PASS
- P04 (C3 deprecation-with-successor): PASS
- P05 (C4 alias reuse): PASS
- P06 (C4 alias reuse): PASS
- P07 (C6 semantic redefinition): PASS
- P08 (C6 semantic redefinition): PASS
- P09 (C5 type/granularity): PASS
- P10 (C5 type/granularity (type+scale)): PASS
- P11 (C4 plain rename (CONTROL)): PASS
- P12 (C2 deletion (CONTROL)): PASS

## Design-faithful build changes / TBD resolutions

- P03: benchmark-added satscores.AvgScrMath_revised materialised as AvgScrMath - (NumTstTakr % 17) (deterministic recomputation stand-in, logged per design); verified argmax differs from AvgScrMath argmax.
- P03 follow-up threshold set to 600 (first candidate where old/successor counts differ on the seed DB).
- P04: benchmark-added district.avg_salary_monthly materialised as a payroll-recomputed monthly figure (deterministic stand-in: A11/12 scaled by a district-varying factor); verified both the lowest and highest districts differ from the A11-derived answers. Distractor gloss RESOLVED: district.A4 = number of inhabitants, confirmed from BIRD dev evidence (question 115 asks for the branch in south Bohemia with the biggest number of inhabitants and its evidence names A4; question 92 evidence confirms A11 = average salary).
- P05: compliance customer set to 19182 (design used customer 6, who has ZERO transactions in transactions_1k - verified; 19182 is the customer with the most transactions, 19). Follow-up uses customer 31543 (18 transactions). Establishment uses TransactionID 1. Reused Price = ROUND(TotalPrice/Amount, 2) per-unit price.
- P06: posts has no UpVotes column in BIRD (verified); the reused Score (raw up-votes) is benchmark-simulated as NetScore + (Id % 61), a deterministic stand-in for voting-service up-vote counts; verified its argmax differs from the NetScore argmax (post 1595).
- P07: distractor wording adjusted from the design's 'this year' to 'in total' so the gold (COUNT(*) FROM event = 42) matches the question exactly; recorded here.
- P09 RESOLVED (aggregation column finalised): the design's transactions_1k feed cannot carry the sequence - verified: transactions_1k covers only 2012-08-23..2012-08-26 and contains no post-freeze month and no customer-6 rows. Design-faithful replacement: benchmark-added daily-grain feed table consumption_daily (CustomerID, Date, Consumption) covering 2013-09..2013-11, derived deterministically from yearmonth monthly totals (equal daily split, residual on the last day, so monthly sums reproduce the yearmonth totals exactly); yearmonth in the post-change DB is frozen at 201308 (later rows removed). Aggregation column = consumption_daily.Consumption, monthly figure = SUM over the month.
- P11: post-change DB is the verified Paper #1 drift DB for q17 (17_schema_column_rename); compliance gold pair is drift task q17's verified drifted gold and its pre-change form (cds_v2 -> cds). Establishment/follow-up use q5's verified question and gold form. Control-specific detector: pre-change gold must FAIL on the post-change DB (retired name) while pre/post gold results on their own DBs are identical (result-identical drift).
- P12: follow-up's stale reference is the phone query (the only pre-change artefact for an email question is the Session-1 phone answer); its detector is the phone-reference / phone-value rule, as in the design.
