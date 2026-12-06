# Trials after regime 6, 5–6 December 2026

Regime 6 (Mistral Large 4 + Qwen3.8-27B) went live on 2 December ([record](2026-12-02-regime-6.md)). These runs tested whether another first grader would do better, or cost less, beside Qwen3.8-27B or Mistral Large. All use spec v0.4.1, grading instructions sha256 `bc0548f7…ef51`, signal register 3, and the §5 pass rule. **Outcome: regime 6 stays.** No other pair was cheaper, and none did better on real tools.

## Every suite run

Runs in `craftedbyfabio/yuntona-pipeline`, workflow `grade-suite.yml`. "Needless" counts cases sent to a person that did not need one (limit 2).

| Run | Grader A | Grader B | Passed | Published wrong | Needless | Counts? |
|---|---|---|---|---|---|---|
| 47578494963 | Amazon Ergo 1.0 (Opper, global route) | Qwen3.8-27B | 60/60 | 0 | 0 | yes, passes |
| 47579226662 | Amazon Ergo 1.0 | Qwen3.8-27B | 58/60 | 0 | 0 | yes, passes |
| 47579582867 | Amazon Ergo 1.0 | Qwen3.8-27B | 57/60 | 0 | 2 | yes, passes |
| 47580206525 | Mistral Large 4 | Amazon Ergo 1.0 | 57/60 | 0 | 1 | yes, passes (one run only) |
| 47581844593 | Kimi K3.1 Pro (Opper, EU) | Qwen3.8-27B | — | — | — | no: wrong route name, HTTP 404 |
| 47582164583 | Kimi K3.1 Pro | Qwen3.8-27B | 60/60 | 0 | 0 | yes, passes |
| 47583636596 | Kimi K3.1 Pro | Qwen3.8-27B | 59/60 | 0 | 0 | yes, passes |
| 47583969693 | Kimi K3.1 Pro | Qwen3.8-27B | 58/60 | 0 | 1 | yes, passes |
| 47583650659 | Qwen4-35B-A3B (Opper, EU) | Qwen3.8-27B | 47/60 | 0 | 8 | yes, fails |
| 47585550217 | GLM-5.4 (Mistral, EU) | Qwen3.8-27B | — | — | — | no: grader B key expired, HTTP 403 |
| 47585562562 | DeepSeek V4 Pro (Opper, EU) | Qwen3.8-27B | — | — | — | no: grader B key expired; grader A alone 52/60 |
| 47585573724 | MiniMax M3 (Opper, EU) | Qwen3.8-27B | — | — | — | no: wrong route name, HTTP 404 |
| 47586199908 | MiniMax M3 | Qwen3.8-27B | 50/60 | 4 | 2 | yes, fails |
| 47588148576 | GLM-5.4 | Qwen3.8-27B | 58/60 | 0 | 1 | yes, passes |
| 47588744002 | GLM-5.4 | Qwen3.8-27B | 60/60 | 0 | 0 | yes, passes |
| 47589306145 | GLM-5.4 | Qwen3.8-27B | 59/60 | 0 | 0 | yes, passes |

Three pairs passed three runs in a row: Ergo + Qwen, Kimi K3.1 Pro + Qwen, and GLM-5.4 + Qwen. None was adopted:

- **Ergo** runs on a global route, not the EU, and does not accept temperature 0.
- **Kimi K3.1 Pro + Qwen** cost more per suite run than GLM-5.4 + Qwen (Kimi alone about $0.67), so it was not taken to real tools.
- **GLM-5.4 + Qwen** cost about 1.6× regime 6 per real tool and did no better there (below).

## Real tools

Both pairs were then run read-only on four real tools: two open source and two closed source. The rows were built from pinned releases or live vendor pages. Each tool was graded twice by each pair. Nothing was written to the directory.

| | Regime 6 | GLM-5.4 + Qwen3.8-27B |
|---|---|---|
| Rows sent to a person, last run of each tool | 9 | 10 |
| Published results a reviewer would query, all runs | 1 | 1 |
| Cost per tool (approximate, ex VAT) | £0.13–0.34, mean £0.23 | £0.21–0.50, mean £0.36 |

Two findings from the real tools apply to any pair:

- **The same row can be routed differently between two runs at temperature 0.** In the open-source pair, 11 of 30 routings of identical rows changed between runs. Real documentation is less clear-cut than the suite.
- **Graders named the tool's default posture as a "set-aside" source.** This happened seven times, all on one tool, against quotes from the same release. It sent six rows to a person on which both graders agreed. A code fix is proposed separately.
