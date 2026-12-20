Markets have memory. Not for direction, but for size.

Volatility Models, Week 2: From ARCH to GARCH(1,1). Last week's field guide mapped the whole zoo; this week we open up the model everything else gets benchmarked against.

Mandelbrot (1963) saw it in cotton prices: large changes tend to be followed by large changes. Engle (1982) turned that into a model. Write rₜ = μ + εₜ, εₜ = σₜ·zₜ, with zₜ i.i.d., mean 0, variance 1, and let variance depend on past squared shocks:

ARCH(q): σ²ₜ = ω + α₁ε²ₜ₋₁ + … + α_q·ε²ₜ₋q

Real data needs many lags. Bollerslev (1986) added one term:

GARCH(1,1): σ²ₜ = ω + α·ε²ₜ₋₁ + β·σ²ₜ₋₁

The derivation, step by step:
1. Substitute back: σ²ₜ = ω/(1−β) + α·Σⱼ βʲ⁻¹·ε²ₜ₋ⱼ. An ARCH(∞) with geometric weights, from three parameters.
2. Let V = E[σ²ₜ]. Because zₜ is independent of the past, E[ε²ₜ] = E[σ²ₜ]·E[z²ₜ] = V. So V = ω + α·V + β·V.
3. Solve: V = ω / (1 − α − β). Finite and positive only if α + β < 1.
4. Substitute ω = V(1 − α − β): Eₜ[σ²ₜ₊ₖ] − V = (α+β)ᵏ⁻¹·(σ²ₜ₊₁ − V). Shocks decay geometrically, with half-life ln 0.5 / ln(α+β).

Why it matters for risk: daily equity fits commonly land with α + β close to 1. At 0.98 the half-life is about 34 trading days. With α = 0.08, β = 0.90 and 20% long-run vol, a shock to 40% vol is still around 32% after 35 trading days. A VaR limit that snaps back to "normal" after a quiet fortnight is undersized.

And the RiskMetrics EWMA with λ = 0.94 is GARCH with ω = 0, α = 0.06, β = 0.94. Since α + β = 1, it never mean-reverts: its forecast stays flat at today's level at every horizon.

Next week: estimating GARCH by maximum likelihood, and forecasting the vol term structure.

References
Mandelbrot, B. (1963). The Variation of Certain Speculative Prices. Journal of Business, 36(4), 394–419.
Engle, R. F. (1982). Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation. Econometrica, 50(4), 987–1008.
Bollerslev, T. (1986). Generalized Autoregressive Conditional Heteroskedasticity. Journal of Econometrics, 31(3), 307–327.

What α + β do you get on your book, and do you trust it?

#QuantFinance #Volatility #GARCH #RiskManagement #Econometrics #QuantNotes
