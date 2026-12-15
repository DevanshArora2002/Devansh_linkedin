Markets have memory. Not for direction, but for size.

Look at any equity index: a 3% day is usually followed by more big days, and quiet weeks cluster together. Returns are close to unpredictable, but their magnitude is not. That is volatility clustering, and GARCH(1,1) is the simplest model that captures it.

The idea fits in one line: today's variance = a long-run anchor + a reaction to yesterday's surprise + a carry-over of yesterday's variance.

σ²ₜ = ω + α·ε²ₜ₋₁ + β·σ²ₜ₋₁

→ α tells you how hard vol jumps on news
→ β tells you how long it stays elevated
→ If α + β < 1, variance drifts back to ω / (1 − α − β)

The practical point: fitted to daily equity returns, α + β usually lands around 0.97 to 0.99. With 0.98, half of a volatility shock is still there after roughly 34 trading days. So a VaR limit or position size calibrated on last month's calm can be badly undersized the week after a shock, and vice versa.

GARCH is not the end of the story (no leverage effect, symmetric response to good and bad news; EGARCH and GJR-GARCH fix that), but it is the baseline every vol model gets compared against.

What do you use in practice: GARCH, realized vol, or implied vol?

#QuantFinance #RiskManagement #Volatility #GARCH #QuantNotes
