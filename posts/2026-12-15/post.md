"What's the volatility?" has at least six different answers, depending on who you ask.

Volatility can't be observed directly, so every desk estimates it, and the model you pick depends on whether you're looking backward at returns or forward from option prices.

Looking back at returns:
→ Historical vol: the standard deviation of the last N daily returns, scaled by √252. Simple, but a crash 59 days ago counts as much as yesterday, and then drops out of the window all at once.
→ EWMA (RiskMetrics): σ²ₜ = λ·σ²ₜ₋₁ + (1 − λ)·r²ₜ₋₁ with λ = 0.94. Recent days matter more, and old shocks fade smoothly.
→ GARCH: EWMA plus a long-run variance level, so forecasts mean-revert instead of staying where today's vol is.
→ GJR-GARCH / EGARCH: a 3% drop lifts vol more than a 3% rally does (the leverage effect).

Looking forward from option prices:
→ Implied vol: the σ that makes Black-Scholes match the market price. It's the market's forecast, plus a risk premium.
→ Local vol (Dupire): σ(S, t) chosen to reproduce the entire implied vol surface exactly.
→ Stochastic vol (Heston): variance is random and mean-reverting, dvₜ = κ(θ − vₜ)dt + ξ√vₜ dWₜ, which gives realistic smile dynamics.

Rule of thumb: for risk and forecasting, use EWMA or GARCH. For pricing and hedging, use implied, local or stochastic vol.

Tomorrow I go deeper into GARCH(1,1). Which of these do you actually use?

#QuantFinance #Volatility #RiskManagement #DerivativesPricing #QuantNotes
