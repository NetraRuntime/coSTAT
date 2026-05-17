# CoStat - Explanation Modes

> Parent: [[CoStat]]
> See also: [[CoStat - Output Formats]], [[CoStat - Requirements]]
> Tags: `#costat` `#explanation` `#communication`

---

## Overview

The same statistical result means different things to different audiences. CoStat generates the correct language automatically based on the selected mode. **Default: Plain English.**

User can switch modes at any time. All modes still report effect sizes — only framing changes.

---

## Mode 1: Plain English (Default)

**Audience**: Anyone without statistics background — general public, undergraduate research participants, clients.

**Principles**:
- No jargon. No test names in the opening sentence.
- Lead with what you found, not how you found it.
- Avoid "statistically significant" alone. Always accompany with magnitude.
- Avoid "prove" or "confirm" — use "suggests" or "provides evidence."

**Template output**:
> "People who received the intervention scored, on average, 4.2 points higher on the outcome measure than those who did not. This difference is unlikely to be due to chance alone (p = 0.006), and is a moderately large difference (Cohen's d = 0.71). We can be 95% confident the true difference is somewhere between 0.4 and 8.0 points."

**Key rules**:
- p-value: report as-is but preceded by "unlikely due to chance (p = ...)"
- Effect size: translate to "small / medium / large" in prose
- CI: "We are 95% confident that the true value is between X and Y"
- Never use: $t$-statistic, degrees of freedom, F-ratio (unless in a footnote)

---

## Mode 2: Statistician Mode

**Audience**: Statistical reviewers, methodologists, quantitative researchers.

**Principles**:
- Full technical precision
- All test statistics, exact p-values, df, CIs
- Assumption check results included
- Non-standard choices (e.g., Welch correction, Holm adjustment) explicitly noted

**Template output**:
> "A Welch two-sample t-test indicated a statistically significant difference in mean outcome between the treatment and control groups, t(52.4) = 2.87, p = .006, two-tailed. The estimated mean difference was 4.2 points (95% CI [0.41, 2.33]). Cohen's d = 0.71 (95% CI [0.20, 1.21]), indicating a medium-large effect. Welch's correction was applied due to heterogeneity of variance (Levene's F(1,58) = 5.12, p = .027). Post hoc power was 0.82."

**Key elements always present**:
- Test name and variant
- Test statistic with df
- Exact p-value (not "< 0.05")
- Effect size with CI
- Assumption check summary

---

## Mode 3: Business Mode

**Audience**: Managers, executives, non-technical stakeholders, decision-makers.

**Principles**:
- Lead with the business implication, not the statistical finding
- Quantify in practical units (%, absolute difference, N more/fewer)
- Avoid all formulas; no mention of p-values in headline
- Frame around decisions: "This means you should / could / might consider..."

**Template output**:
> "The intervention improved outcome scores by an average of 4.2 points compared to control. This is a meaningful improvement (~15% above baseline), and we can be confident this reflects a real effect rather than random variation. Recommendation: the intervention is worth scaling, pending cost-benefit review."

**Key rules**:
- p-value: translate to "we are confident this is a real effect" or provide as footnote only
- Effect size: convert to domain-relevant metric where possible (e.g., % change, NNT)
- CI: "Based on our data, we estimate the true improvement is between X and Y"
- Focus on: decision implications, not statistical machinery

---

## Mode 4: Academic / Report Mode (APA)

**Audience**: Journal articles, theses, academic conference papers.

**Principles**:
- APA 7th edition format by default
- Methods section: describe test choice and rationale, software used
- Results section: report in standard format
- Effect sizes mandatory; p-values reported exactly (APA: "= .006", not "< .05" for non-trivial p)

**Template output (Results section)**:
> "An independent-samples Welch's t-test revealed a statistically significant difference between conditions, t(52.4) = 2.87, p = .006, d = 0.71, 95% CI [0.20, 1.21]. The treatment group (M = 24.6, SD = 5.8) outperformed the control group (M = 20.4, SD = 6.2). Levene's test for equality of variances was significant, F(1, 58) = 5.12, p = .027; therefore, the Welch correction was applied."

**Template output (Methods section)**:
> "Between-group differences in [outcome] were assessed using an independent-samples t-test with the Welch correction applied due to heterogeneity of variance. Assumptions of normality were evaluated using the Shapiro-Wilk test. Effect sizes are reported as Cohen's d with 95% confidence intervals. All analyses were conducted using Python 3.11 with the `pingouin` (v0.5) library."

---

## Mode Comparison: How Each Handles Key Elements

| Element | Plain English | Statistician | Business | Academic/APA |
|---|---|---|---|---|
| Test name | Omitted from headline | Full name + variant | Omitted | Full name in Methods |
| t / F / χ² statistic | Omitted | Always | Omitted | Always |
| df | Omitted | Always | Omitted | Always |
| p-value | "unlikely due to chance (p = ...)" | Exact (e.g., p = .006) | Footnote or omit | Exact; APA format |
| Effect size | Magnitude word (large/small) | Full metric + CI | % change / practical unit | Full metric + CI |
| CI | "between X and Y" | Formal 95% CI [a, b] | "between X and Y" | Formal 95% CI [a, b] |
| Assumption checks | Omitted | Full summary | Omitted | Methods section |
| Conclusion | Practical, hedged | Statistical, precise | Actionable | Academic, hedged |

---

## Related Notes

- [[CoStat - Output Formats]] — which formats support which modes
- [[CoStat - Requirements]] — explanation modes confirmed in user questionnaire
