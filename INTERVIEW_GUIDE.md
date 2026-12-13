# Interview guide — RegRisk

1. **What is ECL?** Probability-weighted discounted expected cash shortfall; PD/LGD/EAD is one modelling approach.
2. **What is PD?** Probability of default over a specified horizon; distinguish conditional and marginal probabilities.
3. **What is LGD?** Economic loss fraction conditional on default, including recovery timing in a full model.
4. **What is EAD?** Exposure expected at default, including relevant future drawings for revolving facilities.
5. **Stage 1?** Twelve-month ECL: lifetime shortfalls associated with defaults possible in the next twelve months, not just cash losses in that period.
6. **Stage 2?** Lifetime ECL after significant increase in credit risk (SICR).
7. **Stage 3?** Lifetime ECL for credit-impaired assets; this project simplifies recovery timing.
8. **How is SICR measured?** Compare credit risk since initial recognition, considering quantitative and qualitative forward-looking indicators. The demo uses a PD ratio and arrears proxy.
9. **Why 30 DPD?** IFRS 9 includes a rebuttable SICR presumption; it is not a universal automatic policy.
10. **Why survival?** Avoid counting the same account as defaulting repeatedly across years.
11. **Why discount?** Reflect time value of money using the applicable effective interest rate.
12. **Why multiple scenarios?** Capture nonlinear responses to plausible future conditions.
13. **How are weights chosen?** In practice use governed economic forecasts and judgement; here they are illustrative constants.
14. **What is sensitivity analysis?** Vary assumptions while holding others fixed to understand model response.
15. **Stress testing versus accounting ECL?** Stress testing explores adverse conditions; accounting ECL uses unbiased probability-weighted estimates.
16. **IRB versus IFRS 9 PD?** IRB capital parameters and accounting estimates have different objectives and calibration requirements; avoid treating them as interchangeable.
17. **How do you validate?** Reconcile inputs, test boundaries, backtest against outcomes, challenge assumptions and review segmentation and calibration.
18. **What SQL controls exist?** Unique IDs, bounds, scenario ordering and weighted ECL reconciliation.
19. **What is missing?** Real forecasts, calibrated models, recovery schedules, cure rules, independent validation and production controls.
20. **What did you personally do?** Describe only work you actually reviewed, reproduced or extended. This is an AI-assisted educational portfolio project, not employer work.
