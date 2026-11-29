# Local community pilot analysis
The original metrics command accepts one row per task with before_minutes and after_minutes. The community trial log instead uses one row per mode and matched pair. Use the new analyzer for the latter:

```bash
python3 src/pilot_analysis.py --csv examples/synthetic_community_trials.csv
```

The example contains fictional observations only: two pairs, 50 manual minutes and 40 assisted minutes, 10 minutes saved (20%), one slower assisted pair. It is not client evidence.

Copy the blank [community trial template](../templates/community_pilot_trials.csv) into approved private storage. Never commit completed records. Use the same scenario code to identify comparable tasks in a pair, even when individual inputs differ. Each pair must have one manual and one assisted row, with order 1 and 2, minutes including review, whole-number rubric scores from 0 to 10, whole-number correction counts, and yes/no flags. Use lowercase yes/no; notes may be blank. Record separate handover competency evidence outside this matched-trial CSV.

Run the command with the private CSV path. Output is aggregate JSON: totals, net time and percentage reduction (null for zero baseline), slower pairs, first-pass and final quality, corrections, approval and independent trial rates by mode, and adverse-event flags. Approval is not factual accuracy; rubric scores are quality proxies. An independent trial rate does not establish second-user competency. An adverse event requires human review regardless of aggregate improvements. The analyzer does not certify consent, comparability, release approval, privacy or success. Report actual sample size and limitations; obtain separate permission to publish results.

See [evaluation methodology](evaluation_methodology.md) for the full success gate and criterion-level factual accuracy records. The analyzer reports trial flags, not distinct incident counts.
