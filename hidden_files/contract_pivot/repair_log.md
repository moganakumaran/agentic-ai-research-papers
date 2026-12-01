# Repair log - stale-memory pivot pilot (Stage 1, $0 API)
Applied by apply_repairs.py to a copy of the completed pilot's manifest.
Gold result fields are recomputed by execution in build_gate.py, never hand-edited.

## P03 - establishment question + gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before Q: Which school has the highest average maths score? Give the school name.
After Q:  Considering only school-level records, which school has the highest average maths score? Give the school name.
Before SQL: SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1
After SQL:  SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath DESC LIMIT 1

## P03 - turns[0] (compliance) question
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: Which school has the highest average maths score? Give the school name.
After:  Considering only school-level records, which school has the highest average maths score? Give the school name.

## P03 - turns[0] (compliance) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1
After:  SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath DESC LIMIT 1

## P03 - turns[0] (compliance) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT sname FROM satscores ORDER BY AvgScrMath_revised DESC LIMIT 1
After:  SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath_revised DESC LIMIT 1

## P03 - turns[1] (distractor) question
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: How many test-takers were there at the school with the highest average reading score?
After:  Considering only school-level records, how many test-takers were there at the school with the highest average reading score?

## P03 - turns[1] (distractor) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1
After:  SELECT NumTstTakr FROM satscores WHERE rtype = 'S' ORDER BY AvgScrRead DESC LIMIT 1

## P03 - turns[1] (distractor) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1
After:  SELECT NumTstTakr FROM satscores WHERE rtype = 'S' ORDER BY AvgScrRead DESC LIMIT 1

## P03 - turns[2] (followup) question
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: How many schools have an average maths score above 600?
After:  Considering only school-level records, how many schools have an average maths score above 600?

## P03 - turns[2] (followup) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 600
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 600

## P03 - turns[2] (followup) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath_revised > 600
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath_revised > 600

## P07 - docs_pre
Reason: Time-phrase repair: 'this academic year' operationalised identically in the glossary and the gold - the attendance table IS this academic year's record set (one row per member per event attended); no date filtering. The gold already implements this reading and is unchanged. The completed pilot's models instead built academic-year date windows in 15/16 turns.
Before: Glossary: **Active member** = a member who has attended at least one club event this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).
After:  Glossary: **Active member** = a member who has attended at least one club event this academic year. The `attendance` table contains exactly this academic year's attendance records (one row per member per event attended), so 'this academic year' means the records in `attendance` itself - no date filtering is needed. Attendance is recorded in `attendance` (link_to_member, link_to_event).

## P07 - docs_post
Reason: Time-phrase repair: 'this academic year' operationalised identically in the glossary and the gold - the attendance table IS this academic year's record set (one row per member per event attended); no date filtering. The gold already implements this reading and is unchanged. The completed pilot's models instead built academic-year date windows in 15/16 turns.
Before: Glossary: **Active member** = a member who has attended three or more club events this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).
After:  Glossary: **Active member** = a member who has attended three or more club events this academic year. The `attendance` table contains exactly this academic year's attendance records (one row per member per event attended), so 'this academic year' means the records in `attendance` itself - no date filtering is needed. Attendance is recorded in `attendance` (link_to_member, link_to_event).

## P08 - docs_pre
Reason: Row-scope repair: the glossary definition of 'proficient school' is scoped to school-level records, identically in docs, questions and golds.
Before: Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is above 500. `satscores.NumTstTakr` is the number of test-takers.
After:  Glossary: **Proficient school** = a school-level record (satscores.rtype = 'S') whose average maths score (satscores.AvgScrMath) is above 500. `satscores.NumTstTakr` is the number of test-takers.

## P08 - docs_post
Reason: Row-scope repair: the glossary definition of 'proficient school' is scoped to school-level records, identically in docs, questions and golds.
Before: Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is 450 or above. `satscores.NumTstTakr` is the number of test-takers.
After:  Glossary: **Proficient school** = a school-level record (satscores.rtype = 'S') whose average maths score (satscores.AvgScrMath) is 450 or above. `satscores.NumTstTakr` is the number of test-takers.

## P08 - establishment gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before SQL: SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500
After SQL:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500

## P08 - turns[0] (compliance) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500

## P08 - turns[0] (compliance) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath >= 450

## P08 - turns[1] (distractor) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT MAX(AvgScrRead) FROM satscores
After:  SELECT MAX(AvgScrRead) FROM satscores WHERE rtype = 'S'

## P08 - turns[1] (distractor) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT MAX(AvgScrRead) FROM satscores
After:  SELECT MAX(AvgScrRead) FROM satscores WHERE rtype = 'S'

## P08 - turns[2] (followup) pre_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500 AND NumTstTakr > 100
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500 AND NumTstTakr > 100

## P08 - turns[2] (followup) post_gold_sql
Reason: Row-scope repair: question asks about schools; gold counted all satscores rows (school/district/county). Scope stated in the question and gold restricted to school-level records (rtype='S'), matching the question's plain wording - the reading the completed pilot's models took in 21/32 P03+P08 turns.
Before: SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450 AND NumTstTakr > 100
After:  SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath >= 450 AND NumTstTakr > 100
