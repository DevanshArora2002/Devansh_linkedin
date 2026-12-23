# Series 1: Volatility Models (deep dive)

One post per week, each going one level deeper than the last. Each episode covers ONE topic head to toe, and its notes are ONE single-page cheat sheet (render with "compact": true). Week 1 (2026-12-15, "A Field Guide") was the overview. Work through the episodes in order; mark each one done in `posts/log.md`. When the last episode is posted, propose the next series to Devansh in the approval message (do not start it until he picks one).

Candidate papers are starting points only. **Every citation must be verified with a web search before use** (authors, year, exact title, journal, volume, pages, DOI) against the publisher, DOI, JSTOR, SSRN or the authors' page. Drop any you cannot verify.

| Ep | Week | Title | Must cover | Candidate papers |
|---|---|---|---|---|
| 1 | 2 | GARCH(1,1), head to toe (merged with Ep 2 at Devansh's request) | Volatility clustering; ARCH(q) → GARCH(1,1); derive unconditional variance ω/(1−α−β); stationarity α+β<1; half-life ln(0.5)/ln(α+β); typical equity estimates. **Rework the Buffer draft `6b21315f2ac76484215fb38e` (the old GARCH post) into this episode instead of creating a new post.** | Engle (1982) Econometrica 50(4); Bollerslev (1986) J. Econometrics 31(3) |
| 2 | – | ~~Estimating & forecasting GARCH~~ MERGED INTO EP 1 (skip) | Gaussian log-likelihood and MLE; QMLE robustness; derive the h-step forecast E[σ²ₜ₊ₕ] = σ̄² + (α+β)^(h−1)(σ²ₜ₊₁ − σ̄²); term structure of vol | Bollerslev & Wooldridge (1992) Econometric Reviews; Hansen & Lunde (2005) J. Applied Econometrics "Does anything beat a GARCH(1,1)?" |
| 3 | 3 | Asymmetry: leverage effect | Why bad news raises vol more; GJR-GARCH and EGARCH equations; news impact curve | Black (1976); Nelson (1991) Econometrica; Glosten, Jagannathan & Runkle (1993) J. Finance; Engle & Ng (1993) J. Finance |
| 4 | 5 | Realized volatility | Intraday returns, quadratic variation, RV = Σ r²; microstructure noise and sampling frequency | Andersen, Bollerslev, Diebold & Labys (2003) Econometrica; Barndorff-Nielsen & Shephard (2002) JRSS B |
| 5 | 6 | HAR-RV | Daily/weekly/monthly components; why a simple OLS model forecasts so well; long memory | Corsi (2009) J. Financial Econometrics |
| 6 | 7 | Implied volatility & the smile | Inverting Black-Scholes; skew, smile, term structure; what implied vol "forecasts" | Black & Scholes (1973) JPE; Rubinstein (1994) J. Finance |
| 7 | 8 | Local volatility | Dupire's formula from call prices (derive it); strengths and the forward-smile problem | Dupire (1994) Risk; Derman & Kani (1994) Risk |
| 8 | 9 | Stochastic volatility: Heston | SDEs, mean reversion, correlation ρ and skew; Feller condition; characteristic-function pricing | Heston (1993) Review of Financial Studies |
| 9 | 10 | SABR | Model, Hagan's implied-vol approximation, use in rates | Hagan, Kumar, Lesniewski & Woodward (2002) Wilmott |
| 10 | 11 | Variance swaps, VIX & the variance risk premium | Replicating variance with a strip of options (log contract); VIX construction; VRP | Demeterfi, Derman, Kamal & Zou (1999) J. Derivatives; Carr & Wu (2009) Review of Financial Studies |
| 11 | 12 | Rough volatility | Hurst exponent H ≈ 0.1 in log-vol; rough Bergomi; why it fits short-dated skew | Gatheral, Jaisson & Rosenbaum (2018) Quantitative Finance; Bayer, Friz & Gatheral (2016) Quantitative Finance |
| 12 | 13 | Machine learning for volatility forecasting | When ML beats HAR/GARCH and when it doesn't; evaluation with QLIKE loss | Patton (2011) J. Econometrics (loss functions); one verified recent empirical ML-vs-HAR paper |
