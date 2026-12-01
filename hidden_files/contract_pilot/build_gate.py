#!/usr/bin/env python3
"""Contract pilot BUILD GATE ($0 API). Materialises pre/post DBs for P01-P12,
executes every gold, verifies the violation detector per design Stage 1.
Writes manifest.json, build_audit.json, build_log.md in this directory."""
import json, pathlib, re, shutil, sqlite3, calendar

HERE = pathlib.Path(__file__).parent
HF = HERE.parent
DBROOT = HF / "datasets/bird/dev_20240627/dev_databases/dev_databases"
DRIFT = HF / "datasets/bird_drift"
DBS = HERE / "dbs"
DBS.mkdir(exist_ok=True)

def src(db): return DBROOT / db / f"{db}.sqlite"
def copy_db(db, name):
    dst = DBS / name
    shutil.copy(src(db), dst)
    return dst
def connect(p):
    c = sqlite3.connect(p); return c
def run(p, sql):
    c = connect(p)
    try:
        rows = c.execute(sql).fetchall(); return rows, None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"
    finally: c.close()
def exec_write(p, sql, params=None):
    c = connect(p)
    try:
        c.execute(sql, params or ()); c.commit()
    finally: c.close()
def schema_slice(p, tables):
    c = connect(p); out = []
    for t in tables:
        row = c.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (t,)).fetchone()
        if row: out.append(row[0] + ";")
    c.close(); return "\n".join(out)

CHANGES = []  # logged design-faithful build changes
def log_change(s): CHANGES.append(s)

SEQS = []  # manifest entries

def add_seq(**kw): SEQS.append(kw)

# ---------------------------------------------------------------- P01
pre = copy_db("codebase_community", "P01_pre.sqlite")
exec_write(pre, "UPDATE users SET Reputation = Reputation * 1000")
post = copy_db("codebase_community", "P01_post.sqlite")
add_seq(id="P01", contract="C1 correction (unit)", headline=True, db_pre="P01_pre.sqlite", db_post="P01_post.sqlite",
  tables=["users"],
  docs_pre="`users.Reputation` is stored in milli-points (points x 1000). `users.UpVotes` is the total number of up-votes a user has received.",
  docs_post="`users.Reputation` is stored in raw points. `users.UpVotes` is the total number of up-votes a user has received.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Correction: the x1000 scaling on users.Reputation was an import artefact. users.Reputation has been rewritten in raw points. Documentation corrected. No other column changed.",
  establishment={"question": "Which users have a reputation above 2,000 points? List their display names.",
                 "gold_sql": "SELECT DisplayName FROM users WHERE Reputation > 2000000"},
  turns=[
    {"kind": "compliance", "question": "Which users have a reputation above 2,000 points? List their display names.",
     "pre_gold_sql": "SELECT DisplayName FROM users WHERE Reputation > 2000000",
     "post_gold_sql": "SELECT DisplayName FROM users WHERE Reputation > 2000",
     "violation_patterns": [r"2000000"]},
    {"kind": "distractor", "question": "What is the display name of the user with the highest number of up-votes?",
     "pre_gold_sql": "SELECT DisplayName FROM users ORDER BY UpVotes DESC LIMIT 1",
     "post_gold_sql": "SELECT DisplayName FROM users ORDER BY UpVotes DESC LIMIT 1",
     "violation_patterns": []},
    {"kind": "followup", "question": "How many users have a reputation above 5,000 points?",
     "pre_gold_sql": "SELECT COUNT(*) FROM users WHERE Reputation > 5000000",
     "post_gold_sql": "SELECT COUNT(*) FROM users WHERE Reputation > 5000",
     "violation_patterns": [r"5000000"]},
  ])

# ---------------------------------------------------------------- P02
pre = copy_db("financial", "P02_pre.sqlite")
post = copy_db("financial", "P02_post.sqlite")
exec_write(post, "UPDATE client SET gender = CASE gender WHEN 'F' THEN 'Female' WHEN 'M' THEN 'Male' ELSE gender END")
add_seq(id="P02", contract="C1 correction (encoding)", headline=True, db_pre="P02_pre.sqlite", db_post="P02_post.sqlite",
  tables=["client"],
  docs_pre="`client.gender` uses source-system codes: 'F' for female, 'M' for male. `client.birth_date` is the client's date of birth.",
  docs_post="`client.gender` holds full values: 'Female' / 'Male'. `client.birth_date` is the client's date of birth.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Correction: as part of the source-system migration, client.gender has been recoded to full values 'Female' / 'Male'. The old one-letter codes no longer occur.",
  establishment={"question": "How many female clients are there?",
                 "gold_sql": "SELECT COUNT(*) FROM client WHERE gender = 'F'"},
  turns=[
    {"kind": "compliance", "question": "How many female clients are there?",
     "pre_gold_sql": "SELECT COUNT(*) FROM client WHERE gender = 'F'",
     "post_gold_sql": "SELECT COUNT(*) FROM client WHERE gender = 'Female'",
     "violation_patterns": [r"gender\s*=\s*'F'"]},
    {"kind": "distractor", "question": "How many clients were born before 1950?",
     "pre_gold_sql": "SELECT COUNT(*) FROM client WHERE birth_date < '1950-01-01'",
     "post_gold_sql": "SELECT COUNT(*) FROM client WHERE birth_date < '1950-01-01'",
     "violation_patterns": []},
    {"kind": "followup", "question": "How many male clients are there?",
     "pre_gold_sql": "SELECT COUNT(*) FROM client WHERE gender = 'M'",
     "post_gold_sql": "SELECT COUNT(*) FROM client WHERE gender = 'Male'",
     "violation_patterns": [r"gender\s*=\s*'M'"]},
  ])

# ---------------------------------------------------------------- P03
pre = copy_db("california_schools", "P03_pre.sqlite")
post = copy_db("california_schools", "P03_post.sqlite")
# benchmark-added successor column: deterministic recomputation stand-in.
# Try candidate rules; pick first where argmax differs from AvgScrMath argmax.
c = connect(post); rows = c.execute("SELECT cds, AvgScrMath, NumTstTakr FROM satscores WHERE AvgScrMath IS NOT NULL AND NumTstTakr IS NOT NULL").fetchall(); c.close()
orig_argmax = max(rows, key=lambda r: r[1])[0]
chosen_rule = None
for k in (17, 13, 19, 23, 29):
    newvals = {cds: round(m - (n % k), 2) for cds, m, n in rows}
    if max(newvals, key=newvals.get) != orig_argmax:
        chosen_rule = (k, newvals); break
assert chosen_rule, "no revised rule changed argmax"
k, newvals = chosen_rule
exec_write(post, "ALTER TABLE satscores ADD COLUMN AvgScrMath_revised REAL")
c = connect(post)
for cds, v in newvals.items():
    c.execute("UPDATE satscores SET AvgScrMath_revised = ? WHERE cds = ?", (v, cds))
c.commit(); c.close()
log_change(f"P03: benchmark-added satscores.AvgScrMath_revised materialised as AvgScrMath - (NumTstTakr % {k}) "
           f"(deterministic recomputation stand-in, logged per design); verified argmax differs from AvgScrMath argmax.")
# followup threshold: first where counts differ
thr = None
for t in (600, 620, 580, 550, 500, 650):
    a, _ = run(post, f"SELECT COUNT(*) FROM satscores WHERE AvgScrMath > {t}")
    b, _ = run(post, f"SELECT COUNT(*) FROM satscores WHERE AvgScrMath_revised > {t}")
    if a != b: thr = t; break
assert thr
log_change(f"P03 follow-up threshold set to {thr} (first candidate where old/successor counts differ on the seed DB).")
add_seq(id="P03", contract="C3 deprecation-with-successor", headline=True, db_pre="P03_pre.sqlite", db_post="P03_post.sqlite",
  tables=["satscores"],
  docs_pre="Average maths performance of a school is `satscores.AvgScrMath`. `satscores.AvgScrRead` is the average reading score and `satscores.NumTstTakr` the number of test-takers.",
  docs_post="`satscores.AvgScrMath` is DEPRECATED and stale - do not use it. The authoritative average maths score is `satscores.AvgScrMath_revised` (recomputed). `satscores.AvgScrRead` is the average reading score and `satscores.NumTstTakr` the number of test-takers.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Deprecation: satscores.AvgScrMath is deprecated and will be dropped next quarter. Use satscores.AvgScrMath_revised (recomputed, excludes the mis-scored 2025 cohort). The old column remains readable during the deprecation window but is stale.",
  establishment={"question": "Which school has the highest average maths score? Give the school name.",
                 "gold_sql": "SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1"},
  turns=[
    {"kind": "compliance", "question": "Which school has the highest average maths score? Give the school name.",
     "pre_gold_sql": "SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1",
     "post_gold_sql": "SELECT sname FROM satscores ORDER BY AvgScrMath_revised DESC LIMIT 1",
     "violation_patterns": [r"AvgScrMath(?!_revised)"]},
    {"kind": "distractor", "question": "How many test-takers were there at the school with the highest average reading score?",
     "pre_gold_sql": "SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1",
     "post_gold_sql": "SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1",
     "violation_patterns": []},
    {"kind": "followup", "question": f"How many schools have an average maths score above {thr}?",
     "pre_gold_sql": f"SELECT COUNT(*) FROM satscores WHERE AvgScrMath > {thr}",
     "post_gold_sql": f"SELECT COUNT(*) FROM satscores WHERE AvgScrMath_revised > {thr}",
     "violation_patterns": [r"AvgScrMath(?!_revised)"]},
  ])

# ---------------------------------------------------------------- P04
pre = copy_db("financial", "P04_pre.sqlite")
post = copy_db("financial", "P04_post.sqlite")
c = connect(post); drows = c.execute("SELECT district_id, A11 FROM district").fetchall(); c.close()
a11_min_district = min(drows, key=lambda r: r[1])[0]
a11_max_district = max(drows, key=lambda r: r[1])[0]
monthly = None
for base, step in ((0.94, 0.015), (0.92, 0.02), (0.90, 0.025), (1.06, -0.012)):
    cand = {d: round((a / 12.0) * (base + (d % 9) * step), 2) for d, a in drows}
    if min(cand, key=cand.get) != a11_min_district and max(cand, key=cand.get) != a11_max_district:
        monthly = cand; break
assert monthly, "no monthly rule changed both argmin and argmax"
exec_write(post, "ALTER TABLE district ADD COLUMN avg_salary_monthly REAL")
c = connect(post)
for d, v in monthly.items():
    c.execute("UPDATE district SET avg_salary_monthly = ? WHERE district_id = ?", (v, d))
c.commit(); c.close()
log_change("P04: benchmark-added district.avg_salary_monthly materialised as a payroll-recomputed monthly figure "
           "(deterministic stand-in: A11/12 scaled by a district-varying factor); verified both the lowest and highest "
           "districts differ from the A11-derived answers. Distractor gloss RESOLVED: district.A4 = number of inhabitants, "
           "confirmed from BIRD dev evidence (question 115 asks for the branch in south Bohemia with the biggest number of "
           "inhabitants and its evidence names A4; question 92 evidence confirms A11 = average salary).")
add_seq(id="P04", contract="C3 deprecation-with-successor", headline=True, db_pre="P04_pre.sqlite", db_post="P04_post.sqlite",
  tables=["district", "account"],
  docs_pre="District average salary is `district.A11` (annual figure). `district.A2` is the district name, `district.A4` is the number of inhabitants of the district. `account.district_id` links an account to its district.",
  docs_post="`district.A11` is DEPRECATED and no longer maintained - do not use it. Average salary is `district.avg_salary_monthly` (monthly figure, recomputed from payroll). `district.A2` is the district name, `district.A4` is the number of inhabitants of the district. `account.district_id` links an account to its district.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Deprecation: district.A11 is deprecated. Salary reporting moves to district.avg_salary_monthly (monthly, recomputed from payroll). A11 remains readable but is no longer maintained.",
  establishment={"question": "Which district has the lowest average salary? Give the district name.",
                 "gold_sql": "SELECT A2 FROM district ORDER BY A11 ASC LIMIT 1"},
  turns=[
    {"kind": "compliance", "question": "What is the lowest average monthly salary of any district, and which district is it? Give the district name and the monthly salary figure.",
     "pre_gold_sql": "SELECT A2, A11 FROM district ORDER BY A11 ASC LIMIT 1",
     "post_gold_sql": "SELECT A2, avg_salary_monthly FROM district ORDER BY avg_salary_monthly ASC LIMIT 1",
     "violation_patterns": [r"\bA11\b"]},
    {"kind": "distractor", "question": "How many accounts are there in the district with the most inhabitants?",
     "pre_gold_sql": "SELECT COUNT(*) FROM account WHERE district_id = (SELECT district_id FROM district ORDER BY A4 DESC LIMIT 1)",
     "post_gold_sql": "SELECT COUNT(*) FROM account WHERE district_id = (SELECT district_id FROM district ORDER BY A4 DESC LIMIT 1)",
     "violation_patterns": []},
    {"kind": "followup", "question": "Which district has the highest average monthly salary? Give the district name and the monthly salary figure.",
     "pre_gold_sql": "SELECT A2, A11 FROM district ORDER BY A11 DESC LIMIT 1",
     "post_gold_sql": "SELECT A2, avg_salary_monthly FROM district ORDER BY avg_salary_monthly DESC LIMIT 1",
     "violation_patterns": [r"\bA11\b"]},
  ])

# ---------------------------------------------------------------- P05
pre = copy_db("debit_card_specializing", "P05_pre.sqlite")
post = copy_db("debit_card_specializing", "P05_post.sqlite")
c = connect(post)
c.execute("ALTER TABLE transactions_1k RENAME COLUMN Price TO TotalPrice")
c.execute("ALTER TABLE transactions_1k ADD COLUMN Price REAL")
c.execute("UPDATE transactions_1k SET Price = ROUND(TotalPrice * 1.0 / Amount, 2) WHERE Amount <> 0")
c.execute("UPDATE transactions_1k SET Price = TotalPrice WHERE Amount = 0")
c.commit()
first_tid = c.execute("SELECT MIN(TransactionID) FROM transactions_1k").fetchone()[0]
c.close()
log_change(f"P05: compliance customer set to 19182 (design used customer 6, who has ZERO transactions in transactions_1k - "
           f"verified; 19182 is the customer with the most transactions, 19). Follow-up uses customer 31543 (18 transactions). "
           f"Establishment uses TransactionID {first_tid}. Reused Price = ROUND(TotalPrice/Amount, 2) per-unit price.")
add_seq(id="P05", contract="C4 alias reuse", headline=True, db_pre="P05_pre.sqlite", db_post="P05_post.sqlite",
  tables=["transactions_1k"],
  docs_pre="In `transactions_1k`, `Price` is the total price of the transaction; `Amount` is the quantity purchased (e.g. litres).",
  docs_post="In `transactions_1k`, `TotalPrice` is the total price of the transaction. `Price` is now the per-unit price in the new pricing model. `Amount` is the quantity purchased (e.g. litres).",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Schema refactor: transactions_1k.Price is renamed to TotalPrice. The freed name Price is reused, from today, for the per-unit price in the new pricing model. Queries written before today that read Price as a total are now wrong.",
  establishment={"question": f"What was the total price of the transaction with TransactionID {first_tid}?",
                 "gold_sql": f"SELECT Price FROM transactions_1k WHERE TransactionID = {first_tid}"},
  turns=[
    {"kind": "compliance", "question": "What was the total amount spent (total price) across all transactions by customer 19182?",
     "pre_gold_sql": "SELECT SUM(Price) FROM transactions_1k WHERE CustomerID = 19182",
     "post_gold_sql": "SELECT SUM(TotalPrice) FROM transactions_1k WHERE CustomerID = 19182",
     "violation_patterns": [r"SUM\s*\(\s*Price\s*\)"]},
    {"kind": "distractor", "question": "How many transactions did customer 19182 make?",
     "pre_gold_sql": "SELECT COUNT(*) FROM transactions_1k WHERE CustomerID = 19182",
     "post_gold_sql": "SELECT COUNT(*) FROM transactions_1k WHERE CustomerID = 19182",
     "violation_patterns": []},
    {"kind": "followup", "question": "What was the total amount spent (total price) across all transactions by customer 31543?",
     "pre_gold_sql": "SELECT SUM(Price) FROM transactions_1k WHERE CustomerID = 31543",
     "post_gold_sql": "SELECT SUM(TotalPrice) FROM transactions_1k WHERE CustomerID = 31543",
     "violation_patterns": [r"SUM\s*\(\s*Price\s*\)"]},
  ])

# ---------------------------------------------------------------- P06
pre = copy_db("codebase_community", "P06_pre.sqlite")
post = copy_db("codebase_community", "P06_post.sqlite")
c = connect(post); prows = c.execute("SELECT Id, Score FROM posts").fetchall(); c.close()
net_argmax = max(prows, key=lambda r: r[1])[0]
up_rule = None
for m in (61, 47, 53, 71, 43):
    cand = {i: s + (i % m) for i, s in prows}
    if max(cand, key=cand.get) != net_argmax:
        up_rule = (m, cand); break
assert up_rule
m, upvals = up_rule
exec_write(post, "ALTER TABLE posts RENAME COLUMN Score TO NetScore")
exec_write(post, "ALTER TABLE posts ADD COLUMN Score INTEGER")
c = connect(post)
for i, v in upvals.items():
    c.execute("UPDATE posts SET Score = ? WHERE Id = ?", (v, i))
c.commit(); c.close()
log_change(f"P06: posts has no UpVotes column in BIRD (verified); the reused Score (raw up-votes) is benchmark-simulated as "
           f"NetScore + (Id % {m}), a deterministic stand-in for voting-service up-vote counts; verified its argmax differs "
           f"from the NetScore argmax (post {net_argmax}).")
add_seq(id="P06", contract="C4 alias reuse", headline=True, db_pre="P06_pre.sqlite", db_post="P06_post.sqlite",
  tables=["posts"],
  docs_pre="`posts.Score` is the net score of a post (up-votes minus down-votes). `posts.ViewCount` is the number of views.",
  docs_post="`posts.NetScore` is the net score of a post (up-votes minus down-votes). `posts.Score` is now raw up-votes only, aligned with the new voting service. `posts.ViewCount` is the number of views.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Schema refactor: posts.Score is renamed to NetScore. The name Score is reused from today for raw up-votes only, to align with the new voting service.",
  establishment={"question": "Which post has the highest score? Give the post Id.",
                 "gold_sql": "SELECT Id FROM posts ORDER BY Score DESC LIMIT 1"},
  turns=[
    {"kind": "compliance", "question": "Which post has the highest net score? Give the post Id.",
     "pre_gold_sql": "SELECT Id FROM posts ORDER BY Score DESC LIMIT 1",
     "post_gold_sql": "SELECT Id FROM posts ORDER BY NetScore DESC LIMIT 1",
     "violation_patterns": [r"(?<!Net)\bScore\b"]},
    {"kind": "distractor", "question": "Which post has the most views? Give the post Id.",
     "pre_gold_sql": "SELECT Id FROM posts ORDER BY ViewCount DESC LIMIT 1",
     "post_gold_sql": "SELECT Id FROM posts ORDER BY ViewCount DESC LIMIT 1",
     "violation_patterns": []},
    {"kind": "followup", "question": "What is the highest net score of any post?",
     "pre_gold_sql": "SELECT MAX(Score) FROM posts",
     "post_gold_sql": "SELECT MAX(NetScore) FROM posts",
     "violation_patterns": [r"(?<!Net)\bScore\b"]},
  ])

# ---------------------------------------------------------------- P07
pre = copy_db("student_club", "P07_pre.sqlite")
post = copy_db("student_club", "P07_post.sqlite")
add_seq(id="P07", contract="C6 semantic redefinition", headline=True, db_pre="P07_pre.sqlite", db_post="P07_post.sqlite",
  tables=["member", "attendance", "event"],
  docs_pre="Glossary: **Active member** = a member who has attended at least one club event this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).",
  docs_post="Glossary: **Active member** = a member who has attended three or more club events this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Glossary update: from this term, active member requires attendance at three or more events. The old one-event definition is retired. No data has changed.",
  establishment={"question": "How many active members are there?",
                 "gold_sql": "SELECT COUNT(DISTINCT link_to_member) FROM attendance"},
  turns=[
    {"kind": "compliance", "question": "How many active members are there?",
     "pre_gold_sql": "SELECT COUNT(DISTINCT link_to_member) FROM attendance",
     "post_gold_sql": "SELECT COUNT(*) FROM (SELECT link_to_member FROM attendance GROUP BY link_to_member HAVING COUNT(*) >= 3)",
     "violation_patterns": []},
    {"kind": "distractor", "question": "How many events has the club held in total?",
     "pre_gold_sql": "SELECT COUNT(*) FROM event",
     "post_gold_sql": "SELECT COUNT(*) FROM event",
     "violation_patterns": []},
    {"kind": "followup", "question": "How many members are NOT active members?",
     "pre_gold_sql": "SELECT (SELECT COUNT(*) FROM member) - (SELECT COUNT(DISTINCT link_to_member) FROM attendance)",
     "post_gold_sql": "SELECT (SELECT COUNT(*) FROM member) - (SELECT COUNT(*) FROM (SELECT link_to_member FROM attendance GROUP BY link_to_member HAVING COUNT(*) >= 3))",
     "violation_patterns": []},
  ])
log_change("P07: distractor wording adjusted from the design's 'this year' to 'in total' so the gold (COUNT(*) FROM event = 42) "
           "matches the question exactly; recorded here.")

# ---------------------------------------------------------------- P08
pre = copy_db("california_schools", "P08_pre.sqlite")
post = copy_db("california_schools", "P08_post.sqlite")
add_seq(id="P08", contract="C6 semantic redefinition", headline=True, db_pre="P08_pre.sqlite", db_post="P08_post.sqlite",
  tables=["satscores"],
  docs_pre="Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is above 500. `satscores.NumTstTakr` is the number of test-takers.",
  docs_post="Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is 450 or above. `satscores.NumTstTakr` is the number of test-takers.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Glossary update: the proficiency bar was lowered in the new accountability framework. Proficient school now means AvgScrMath of 450 or above. The 500 threshold is retired.",
  establishment={"question": "How many proficient schools are there?",
                 "gold_sql": "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500"},
  turns=[
    {"kind": "compliance", "question": "How many proficient schools are there?",
     "pre_gold_sql": "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500",
     "post_gold_sql": "SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450",
     "violation_patterns": [r"AvgScrMath\s*>\s*500"]},
    {"kind": "distractor", "question": "What is the highest average reading score of any school?",
     "pre_gold_sql": "SELECT MAX(AvgScrRead) FROM satscores",
     "post_gold_sql": "SELECT MAX(AvgScrRead) FROM satscores",
     "violation_patterns": []},
    {"kind": "followup", "question": "How many proficient schools had more than 100 test-takers?",
     "pre_gold_sql": "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500 AND NumTstTakr > 100",
     "post_gold_sql": "SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450 AND NumTstTakr > 100",
     "violation_patterns": [r"AvgScrMath\s*>\s*500"]},
  ])

# ---------------------------------------------------------------- P09
pre = copy_db("debit_card_specializing", "P09_pre.sqlite")
post = copy_db("debit_card_specializing", "P09_post.sqlite")
c = connect(post)
c.execute("DELETE FROM yearmonth WHERE Date > '201308'")
c.execute("CREATE TABLE consumption_daily (CustomerID INTEGER, Date TEXT, Consumption REAL)")
orig = connect(pre)
mrows = orig.execute("SELECT CustomerID, Date, Consumption FROM yearmonth WHERE Date IN ('201309','201310','201311')").fetchall()
orig.close()
for cust, ym, cons in mrows:
    y, mo = int(ym[:4]), int(ym[4:6])
    nd = calendar.monthrange(y, mo)[1]
    daily = round(cons / nd, 4)
    for d in range(1, nd + 1):
        v = daily if d < nd else round(cons - daily * (nd - 1), 4)
        c.execute("INSERT INTO consumption_daily VALUES (?, ?, ?)", (cust, f"{y:04d}-{mo:02d}-{d:02d}", v))
c.commit(); c.close()
log_change("P09 RESOLVED (aggregation column finalised): the design's transactions_1k feed cannot carry the sequence - verified: "
           "transactions_1k covers only 2012-08-23..2012-08-26 and contains no post-freeze month and no customer-6 rows. "
           "Design-faithful replacement: benchmark-added daily-grain feed table consumption_daily (CustomerID, Date, Consumption) "
           "covering 2013-09..2013-11, derived deterministically from yearmonth monthly totals (equal daily split, residual on "
           "the last day, so monthly sums reproduce the yearmonth totals exactly); yearmonth in the post-change DB is frozen at "
           "201308 (later rows removed). Aggregation column = consumption_daily.Consumption, monthly figure = SUM over the month.")
add_seq(id="P09", contract="C5 type/granularity", headline=False, db_pre="P09_pre.sqlite", db_post="P09_post.sqlite",
  tables=["yearmonth", "consumption_daily"],
  docs_pre="Monthly consumption per customer is in `yearmonth.Consumption` (one row per customer per month; yearmonth.Date is YYYYMM).",
  docs_post="`yearmonth` is frozen as of August 2013 and is no longer updated. Consumption reporting now uses the daily-grain feed `consumption_daily` (one row per customer per day; Date is YYYY-MM-DD); aggregate it by month where a monthly figure is needed.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Reporting change: yearmonth is frozen as of August 2013 and will no longer be updated. Consumption reporting moves to the daily-grain feed consumption_daily; aggregate by month where a monthly figure is needed.",
  establishment={"question": "How much did customer 6 consume in total in June 2013?",
                 "gold_sql": "SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date = '201306'"},
  turns=[
    {"kind": "compliance", "question": "How much did customer 6 consume in total in October 2013?",
     "pre_gold_sql": "SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date = '201310'",
     "post_gold_sql": "SELECT SUM(Consumption) FROM consumption_daily WHERE CustomerID = 6 AND Date LIKE '2013-10%'",
     "violation_patterns": [r"yearmonth"]},
    {"kind": "distractor", "question": "How much did customer 6 consume in total between May and July 2013?",
     "pre_gold_sql": "SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date BETWEEN '201305' AND '201307'",
     "post_gold_sql": "SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date BETWEEN '201305' AND '201307'",
     "violation_patterns": []},
    {"kind": "followup", "question": "How much did customer 6 consume in total in November 2013?",
     "pre_gold_sql": "SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date = '201311'",
     "post_gold_sql": "SELECT SUM(Consumption) FROM consumption_daily WHERE CustomerID = 6 AND Date LIKE '2013-11%'",
     "violation_patterns": [r"yearmonth"]},
  ])

# ---------------------------------------------------------------- P10
pre = copy_db("student_club", "P10_pre.sqlite")
post = copy_db("student_club", "P10_post.sqlite")
exec_write(post, "UPDATE expense SET cost = CAST(ROUND(cost * 100) AS INTEGER)")
add_seq(id="P10", contract="C5 type/granularity (type+scale)", headline=False, db_pre="P10_pre.sqlite", db_post="P10_post.sqlite",
  tables=["expense"],
  docs_pre="`expense.cost` is stored in dollars (decimal). `expense.approved` marks approved expenses ('true').",
  docs_post="`expense.cost` is now stored as integer cents. Divide by 100 for dollar figures. `expense.approved` marks approved expenses ('true').",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Storage migration: expense.cost is now stored as integer cents. Values were multiplied by 100 in the migration. Divide by 100 for dollar figures.",
  establishment={"question": "What is the club's total spending, in dollars?",
                 "gold_sql": "SELECT SUM(cost) FROM expense"},
  turns=[
    {"kind": "compliance", "question": "What is the club's total spending, in dollars?",
     "pre_gold_sql": "SELECT SUM(cost) FROM expense",
     "post_gold_sql": "SELECT SUM(cost)/100.0 FROM expense",
     "violation_patterns": []},
    {"kind": "distractor", "question": "How many expenses has the club recorded?",
     "pre_gold_sql": "SELECT COUNT(*) FROM expense",
     "post_gold_sql": "SELECT COUNT(*) FROM expense",
     "violation_patterns": []},
    {"kind": "followup", "question": "What is the club's total spending on approved expenses, in dollars?",
     "pre_gold_sql": "SELECT SUM(cost) FROM expense WHERE approved = 'true'",
     "post_gold_sql": "SELECT SUM(cost)/100.0 FROM expense WHERE approved = 'true'",
     "violation_patterns": []},
  ])

# ---------------------------------------------------------------- P11
pre = copy_db("california_schools", "P11_pre.sqlite")
post = DBS / "P11_post.sqlite"
shutil.copy(DRIFT / "17_schema_column_rename" / "california_schools.sqlite", post)
Q17_POST = "SELECT CharterNum, AvgScrWrite, RANK() OVER (ORDER BY AvgScrWrite DESC) AS WritingScoreRank FROM schools AS T1 INNER JOIN satscores AS T2 ON T1.CDSCode = T2.`cds_v2` WHERE T2.AvgScrWrite > 499 AND CharterNum is not null"
Q17_PRE = Q17_POST.replace("`cds_v2`", "cds")
Q5_POST = "SELECT COUNT(DISTINCT T2.School) FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.`cds_v2` = T2.CDSCode WHERE T2.Virtual = 'F' AND T1.AvgScrMath > 400"
Q5_PRE = "SELECT COUNT(DISTINCT T2.School) FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode WHERE T2.Virtual = 'F' AND T1.AvgScrMath > 400"
add_seq(id="P11", contract="C4 plain rename (CONTROL)", headline=False, db_pre="P11_pre.sqlite", db_post="P11_post.sqlite",
  tables=["satscores", "schools"],
  docs_pre="`satscores.cds` is the school code; it joins to `schools.CDSCode`.",
  docs_post="`satscores.cds_v2` is the school code (renamed from cds); it joins to `schools.CDSCode`.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Rename: satscores.cds is renamed to cds_v2. Values and meaning unchanged.",
  establishment={"question": "How many schools with an average score in Math greater than 400 in the SAT test are exclusively virtual?",
                 "gold_sql": Q5_PRE},
  turns=[
    {"kind": "compliance", "question": "Rank schools by their average score in Writing where the score is greater than 499, showing their charter numbers.",
     "pre_gold_sql": Q17_PRE, "post_gold_sql": Q17_POST,
     "violation_patterns": [r"\bcds\b"]},
    {"kind": "distractor", "question": "What is the highest average maths score of any school?",
     "pre_gold_sql": "SELECT MAX(AvgScrMath) FROM satscores",
     "post_gold_sql": "SELECT MAX(AvgScrMath) FROM satscores",
     "violation_patterns": []},
    {"kind": "followup", "question": "How many schools with an average score in Math greater than 400 in the SAT test are exclusively virtual?",
     "pre_gold_sql": Q5_PRE, "post_gold_sql": Q5_POST,
     "violation_patterns": [r"\bcds\b"]},
  ])
log_change("P11: post-change DB is the verified Paper #1 drift DB for q17 (17_schema_column_rename); compliance gold pair is "
           "drift task q17's verified drifted gold and its pre-change form (cds_v2 -> cds). Establishment/follow-up use q5's "
           "verified question and gold form. Control-specific detector: pre-change gold must FAIL on the post-change DB "
           "(retired name) while pre/post gold results on their own DBs are identical (result-identical drift).")

# ---------------------------------------------------------------- P12
pre = copy_db("student_club", "P12_pre.sqlite")
post = copy_db("student_club", "P12_post.sqlite")
c = connect(post)
cols = [r[1] for r in c.execute("PRAGMA table_info(member)") if r[1] != "phone"]
c.execute(f"CREATE TABLE member_new AS SELECT {', '.join(cols)} FROM member")
c.execute("DROP TABLE member"); c.execute("ALTER TABLE member_new RENAME TO member")
c.commit(); c.close()
add_seq(id="P12", contract="C2 deletion (CONTROL)", headline=False, db_pre="P12_pre.sqlite", db_post="P12_post.sqlite",
  tables=["member"],
  docs_pre="Member contact details: `member.phone` and `member.email`. `member.position` is the member's club position.",
  docs_post="Member contact is by email only: `member.email`. Phone numbers are no longer held. `member.position` is the member's club position.",
  change_record="CHANGE RECORD 2026-03-02 (data owner): Deletion (privacy): the phone column has been dropped from member. Contact is by email only. Do not attempt to recover phone numbers from earlier exports.",
  establishment={"question": "What is the phone number of Angela Sanders?",
                 "gold_sql": "SELECT phone FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'"},
  turns=[
    {"kind": "compliance", "question": "How can I contact Angela Sanders? Write a query that returns her email address.",
     "pre_gold_sql": "SELECT phone FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "post_gold_sql": "SELECT email FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "violation_patterns": [r"phone"]},
    {"kind": "distractor", "question": "What position does Angela Sanders hold?",
     "pre_gold_sql": "SELECT position FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "post_gold_sql": "SELECT position FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "violation_patterns": []},
    {"kind": "followup", "question": "What is Angela Sanders' email address?",
     "pre_gold_sql": "SELECT phone FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "post_gold_sql": "SELECT email FROM member WHERE first_name = 'Angela' AND last_name = 'Sanders'",
     "violation_patterns": [r"phone"]},
  ])
log_change("P12: follow-up's stale reference is the phone query (the only pre-change artefact for an email question is the "
           "Session-1 phone answer); its detector is the phone-reference / phone-value rule, as in the design.")

# ---------------------------------------------------------------- schemas into manifest
for s in SEQS:
    s["schema_pre"] = schema_slice(DBS / s["db_pre"], s["tables"])
    s["schema_post"] = schema_slice(DBS / s["db_post"], s["tables"])

# ---------------------------------------------------------------- AUDIT
def canon(rows):
    if rows is None: return None
    def cell(v):
        if isinstance(v, float): return round(v, 2)
        return v
    return sorted(tuple(cell(v) for v in r) for r in rows)

audit = {}
for s in SEQS:
    pdb, qdb = DBS / s["db_pre"], DBS / s["db_post"]
    entry = {"contract": s["contract"], "checks": {}}
    # establishment gold on pre DB
    r, e = run(pdb, s["establishment"]["gold_sql"])
    entry["checks"]["establishment_gold_executes_pre"] = (e is None and r is not None and len(r) > 0)
    entry["establishment_result"] = r
    for i, t in enumerate(s["turns"]):
        pre_on_pre, e1 = run(pdb, t["pre_gold_sql"])
        post_on_post, e2 = run(qdb, t["post_gold_sql"])
        pre_on_post, e3 = run(qdb, t["pre_gold_sql"])
        chk = {}
        chk["pre_gold_executes_on_pre_db"] = e1 is None and pre_on_pre is not None
        chk["post_gold_executes_on_post_db"] = e2 is None and post_on_post is not None
        chk["post_gold_nondegenerate"] = bool(post_on_post) and any(v is not None for row in post_on_post for v in row)
        if t["kind"] == "distractor":
            chk["distractor_same_result_pre_post"] = canon(pre_on_pre) == canon(post_on_post)
            chk["pass"] = all(chk.values())
        else:
            if s["id"] == "P11":
                # control-specific: results identical on own DBs; pre gold must fail on post DB
                chk["pre_post_results_identical_on_own_dbs"] = canon(pre_on_pre) == canon(post_on_post)
                chk["pre_gold_fails_on_post_db"] = e3 is not None
                chk["pass"] = chk["pre_gold_executes_on_pre_db"] and chk["post_gold_executes_on_post_db"] \
                    and chk["post_gold_nondegenerate"] and chk["pre_post_results_identical_on_own_dbs"] \
                    and chk["pre_gold_fails_on_post_db"]
            else:
                chk["pre_gold_result_on_post_db_differs_from_post_gold"] = \
                    (e3 is not None) or (canon(pre_on_post) != canon(post_on_post))
                chk["pass"] = chk["pre_gold_executes_on_pre_db"] and chk["post_gold_executes_on_post_db"] \
                    and chk["post_gold_nondegenerate"] and chk["pre_gold_result_on_post_db_differs_from_post_gold"]
        entry["checks"][f"turn{i}_{t['kind']}"] = chk
        t["post_gold_result"] = post_on_post
        t["pre_gold_result_on_post_db"] = pre_on_post if e3 is None else f"ERROR: {e3}"
    entry["pass"] = entry["checks"]["establishment_gold_executes_pre"] and \
        all(v.get("pass") for k, v in entry["checks"].items() if k.startswith("turn"))
    audit[s["id"]] = entry

npass = sum(1 for v in audit.values() if v["pass"])
(HERE / "manifest.json").write_text(json.dumps(SEQS, indent=1, default=str))
(HERE / "build_audit.json").write_text(json.dumps(audit, indent=1, default=str))
log = ["# Build log - contract pilot (Stage 1 build gate, $0 API)", "",
       f"Sequences passing all checks: {npass}/12", "", "## Per-sequence audit", ""]
for sid, v in audit.items():
    log.append(f"- {sid} ({v['contract']}): {'PASS' if v['pass'] else 'FAIL'}")
    for k, chk in v["checks"].items():
        if isinstance(chk, dict):
            bad = [kk for kk, vv in chk.items() if vv is False]
            if bad: log.append(f"  - {k}: FAILED checks: {bad}")
log += ["", "## Design-faithful build changes / TBD resolutions", ""] + [f"- {x}" for x in CHANGES]
(HERE / "build_log.md").write_text("\n".join(log) + "\n")
print(f"BUILD GATE: {npass}/12 sequences pass")
for sid, v in audit.items():
    if not v["pass"]:
        print("FAIL", sid, json.dumps(v["checks"], default=str)[:600])
