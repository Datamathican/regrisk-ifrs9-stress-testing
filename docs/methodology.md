# Methodology and limitations

Synthetic independent accounts, seed 42. No fitted PD/LGD models or real macroeconomic forecasts. Annual conditional PD is constant within each scenario; marginal default probability is survival times hazard. EAD amortises linearly, LGD is capped at one, losses discounted at original effective interest rate. Stage 1 covers defaults within one year; Stage 2 covers remaining contractual years. Stage 3 uses immediate EAD times LGD, a simplified recovery shortfall rather than a recovery cash-flow schedule.

Stage 3 takes precedence (default flag or 90 DPD); Stage 2 uses 30 DPD or doubled origination PD; otherwise Stage 1. These are illustrative rules, not a complete SICR assessment, rebuttable presumption policy or cure framework. Stage remains fixed across scenarios. Scenario weights and PD/LGD multipliers are assumptions, not estimated macroeconomic relationships. No prepayment, revolving facilities, undrawn commitments, collateral valuation, overlays, post-model adjustments, backtesting or independent validation. No claim of IFRS 9 compliance.

SQL checks reconcile weighted losses, unique IDs, loss bounds and scenario ordering. Sensitivity varies baseline PD only, holding staging and LGD fixed. Results are in GBP.
