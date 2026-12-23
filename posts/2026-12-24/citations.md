# Verified citations: 2026-12-24 (Volatility Models, Week 2: GARCH(1,1), head to toe)

Reworked 2026-12-23 at Devansh's request (GARCH only, full depth, notes as a cheat sheet). Mandelbrot (1963) dropped to keep 4 references.

1. Engle, R. F. (1982). Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation. Econometrica, 50(4), 987–1008. JSTOR 1912773.
   - Econometric Society page (vol 50, issue 4, July 1982, pp. 987–1008): https://www.econometricsociety.org/publications/econometrica/1982/07/01/autoregressive-conditional-heteroscedasticity-estimates
   - RePEc gives pp. 987–1007; publisher range used. DOI not confirmed, so not cited.
2. Bollerslev, T. (1986). Generalized Autoregressive Conditional Heteroskedasticity. Journal of Econometrics, 31(3), 307–327. DOI 10.1016/0304-4076(86)90063-1.
   - https://scholars.duke.edu/display/pub651658
   - https://ideas.repec.org/a/eee/econom/v31y1986i3p307-327.html
3. Bollerslev, T. & Wooldridge, J. M. (1992). Quasi-Maximum Likelihood Estimation and Inference in Dynamic Models with Time-Varying Covariances. Econometric Reviews, 11(2), 143–172. DOI 10.1080/07474939208800229.
   - Duke Scholars (authors, vol 11, issue 2, pp. 143–172, DOI): https://scholars.duke.edu/publication/651646
   - Scilit (Taylor & Francis, Vol. 11 (2), 143-172, DOI): https://www.scilit.net/publications/8c583f593805f34cee0c17092e3be016
4. Hansen, P. R. & Lunde, A. (2005). A Forecast Comparison of Volatility Models: Does Anything Beat a GARCH(1,1)? Journal of Applied Econometrics, 20(7), 873–889. DOI 10.1002/jae.800.
   - EconPapers (vol 20, issue 7, 873-889, DOI; abstract: 330 ARCH-type models; no evidence GARCH(1,1) is outperformed on exchange rates; clearly inferior to leverage models on IBM): https://econpapers.repec.org/RePEc:jae:japmet:v:20:y:2005:i:7:p:873-889
   - Scilit (Wiley, Vol. 20 (7), 873-889, DOI): https://scilit.com/publications/1f1db6a261dc09f4a42d094e9784bdea
   - Author order Hansen, Lunde: ZBW JAE data archive https://journaldata.zbw.eu/dataset/df4a6460-fe5e-4460-a7bb-b05cdbfed576 and working paper https://www.bauer.uh.edu/rsusmel/phd/HansenLunde_Garch.pdf (EconPapers lists Lunde first).

Numbers checked in Python (alpha=0.08, beta=0.90): half-life 34.3 days; kurtosis 4.43 (simulation 4.44); rho1 0.205 (simulation 0.205); avg vol from 40% toward 20%: 1M 37.3%, 3M 32.9%, 1Y 25.2%; 35-day-ahead vol 31.7%.
