# Official exam-scope snapshot

## Snapshot details

- Captured: 26 December 2026.
- Exam: AWS Certified Solutions Architect – Professional (SAP-C03).
- Official guide: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html>
- Service/feature list: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html>
- Domain task and skill pages are linked in each row of `coverage/tasks.csv` and `coverage/skills.csv`.
- Snapshot counts: 5 domains, 105 service/feature entries, 21 tasks, 115 skills.

AWS calls the service/feature list non-exhaustive and subject to change. These files are a dated study baseline, not a promise that the exam contains only these items or that AWS will not revise them.

## Refresh procedure

1. Compare the current official exam guide, all five domain pages, and the in-scope services page with the snapshot.
2. Update `coverage/domains.csv`, `services.csv`, `tasks.csv`, and `skills.csv` together, preserving official wording, IDs, categories, and source links.
3. Review every changed or removed item and its scenario mapping. Do not silently keep stale rows or mark new rows complete.
4. Update the captured date, counts, README summary, and expected counts in `scripts/check_coverage.py` in the same PR.
5. Record the guide change and review outcome in that PR's ticket and evidence file.

Do not refresh from third-party exam dumps. Use AWS's official exam guide as the scope source and independently author all practice prompts and explanations.

