A 2% drop and a 2% rally are not the same news. Your volatility model should know that.

Volatility Models, Week 3: Asymmetry and the leverage effect. Last week's GARCH(1,1) only sees ε²: a fall and a rise of equal size move vol equally. Equity data disagree. Cheat sheet attached.

① The fix: GJR-GARCH
σ²ₜ = ω + (α + γIₜ₋₁)ε²ₜ₋₁ + βσ²ₜ₋₁, with Iₜ₋₁ = 1 if εₜ₋₁ < 0.
After a rise the slope on ε² is α; after a fall it is α+γ. γ > 0 is the leverage effect; γ = 0 gives back GARCH.

② Long-run variance, derived
1. Let V = E[σ²ₜ] = E[ε²ₜ].
2. With symmetric zₜ, half of ε² comes on down days: E[Iε²] = V·E[z²1{z<0}] = V/2.
3. V = ω + αV + (γ/2)V + βV ⇒ V = ω/(1 − α − γ/2 − β).
4. Persistence is p = α + γ/2 + β (not α+γ+β), stationarity needs p < 1, half-life = ln 0.5/ln p.

③ EGARCH and the news impact curve
Nelson's EGARCH: ln σ²ₜ = ω + β ln σ²ₜ₋₁ + α(|zₜ₋₁| − E|z|) + θzₜ₋₁. Logs keep σ² positive with no sign constraints; θ < 0 is the asymmetry. Engle & Ng's news impact curve plots σ²ₜ against yesterday's shock: a parabola for GARCH, steeper on the left for GJR. On daily Japanese stock returns they found GJR the best parametric model; EGARCH caught most of the asymmetry but its variance was too variable.

④ Why it matters
Take α = 0.02, γ = 0.12, β = 0.90: p = 0.98, half-life ≈ 34 days. At 20% vol, a −2σ day lifts next-day vol to 24.3%; a +2σ day leaves it at 20.0%. Symmetric GARCH with the same persistence (α = 0.08, β = 0.90) says 22.3% either way: too much risk after rallies, too little after selloffs, exactly when VaR and margin matter.
And because vol rises when prices fall, multi-period returns get a negative skew, the same direction as the equity put skew.

Next week: realized volatility, measuring σ from intraday data.

References
Nelson, D. B. (1991). Conditional Heteroskedasticity in Asset Returns: A New Approach. Econometrica.
Glosten, L., Jagannathan, R. & Runkle, D. E. (1993). On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks. Journal of Finance.
Engle, R. & Ng, V. K. (1993). Measuring and Testing the Impact of News on Volatility. Journal of Finance.

Do you fit GJR or EGARCH on your book, and how big is your γ?

#QuantFinance #Volatility #GARCH #RiskManagement #Econometrics #QuantNotes
