Markets have memory. Not for direction, but for size.

Volatility Models, Week 2: GARCH(1,1), head to toe. Last week mapped the zoo; this week we take apart the model everything else is benchmarked against. One-page cheat sheet attached: save it for later.

① The model
rₜ = μ + εₜ, εₜ = σₜzₜ, zₜ i.i.d. (0,1).
Engle (1982), ARCH(q): σ²ₜ = ω + Σ αᵢε²ₜ₋ᵢ
Bollerslev (1986), GARCH(1,1): σ²ₜ = ω + αε²ₜ₋₁ + βσ²ₜ₋₁
Back-substitute: an ARCH(∞) with geometric weights, from 3 parameters.

② Properties, derived
1. V = E[σ²ₜ] = E[ε²ₜ], so V = ω + αV + βV ⇒ V = ω/(1−α−β). Needs α+β < 1.
2. With νₜ = ε²ₜ − σ²ₜ: ε²ₜ = ω + (α+β)ε²ₜ₋₁ + νₜ − βνₜ₋₁. Squared returns are ARMA(1,1), autocorrelation decays at rate α+β. That is volatility clustering.
3. Even with normal zₜ, kurtosis = 3(1−(α+β)²)/(1−(α+β)²−2α²) > 3. Fat tails come for free.

③ Estimation & forecasting
Maximise log L = −½ Σ [ln 2π + ln σ²ₜ + ε²ₜ/σ²ₜ]. If zₜ isn't normal, the estimates stay consistent as QMLE; use robust standard errors (Bollerslev & Wooldridge, 1992).
Forecast: Eₜ[σ²ₜ₊ₖ] = V + (α+β)ᵏ⁻¹(σ²ₜ₊₁ − V). Half-life = ln 0.5 / ln(α+β).

④ Why it matters
α = 0.08, β = 0.90, long-run vol 20%, vol today at 40%. Half-life ≈ 34 trading days. Average vol over the horizon: 1M ≈ 37%, 3M ≈ 33%, 1Y ≈ 25%.
So σ√T overstates multi-period risk in a vol spike and understates it in a calm. Price and limit off the GARCH term structure.
RiskMetrics EWMA (λ = 0.94) is GARCH with ω = 0, α+β = 1: no mean reversion, flat forecast at every horizon.
As a benchmark it is tough: comparing 330 models, Hansen & Lunde (2005) found no evidence anything beats it on DM-$ FX, while leverage models clearly beat it on IBM. Its blind spot: good and bad news move vol equally.

Next week: asymmetry. The leverage effect, GJR-GARCH and EGARCH.

References
Engle, R. F. (1982). Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation. Econometrica.
Bollerslev, T. (1986). Generalized Autoregressive Conditional Heteroskedasticity. Journal of Econometrics.
Bollerslev, T. & Wooldridge, J. M. (1992). Quasi-Maximum Likelihood Estimation and Inference in Dynamic Models with Time-Varying Covariances. Econometric Reviews.
Hansen, P. R. & Lunde, A. (2005). A Forecast Comparison of Volatility Models: Does Anything Beat a GARCH(1,1)? Journal of Applied Econometrics.

What α+β do you get on your book, and do you trust it?

#QuantFinance #Volatility #GARCH #RiskManagement #Econometrics #QuantNotes
