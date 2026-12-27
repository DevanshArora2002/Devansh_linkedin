# Verified citations: 2026-12-29 (Volatility Models, Week 3: Asymmetry and the leverage effect)

Black (1976), "Studies of Stock Price Volatility Changes" (ASA Proceedings), dropped: no publisher/DOI/JSTOR page found to confirm the details.

1. Nelson, D. B. (1991). Conditional Heteroskedasticity in Asset Returns: A New Approach. Econometrica, 59(2), 347–370. DOI 10.2307/2938260 (JSTOR 2938260).
   - Econometric Society (single author Daniel B. Nelson, vol 59, issue 2, March 1991, pp. 347–370): https://www.econometricsociety.org/publications/econometrica/1991/03/01/conditional-heteroskedasticity-asset-returns-new-approach
   - Scilit (DOI 10.2307/2938260, vol 59 issue 2, p. 347): https://scilit.com/publications/bd807c7646718606161690a665d806a0
   - EconPapers (abstract: exponential ARCH, CRSP VW index 1962–1987): https://econpapers.repec.org/RePEc:ecm:emetrp:v:59:y:1991:i:2:p:347-70
2. Glosten, L., Jagannathan, R. & Runkle, D. E. (1993). On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks. Journal of Finance, 48(5), 1779–1801. JSTOR 2329067.
   - EconPapers (authors in order, vol 48, issue 5, pp. 1779–1801; abstract: negative unanticipated returns revise conditional volatility up, positive ones down): https://econpapers.repec.org/RePEc:bla:jfinan:v:48:y:1993:i:5:p:1779-1801
   - Kellogg faculty page (issue 5, pp. 1779–1801, JSTOR 2329067): https://www.kellogg.northwestern.edu/faculty/research/detail/1993/on-the-relation-between-the-expected-value-and-the
   - DOI not shown on any page checked, so not cited. Middle initial of Glosten not confirmed, so omitted.
3. Engle, R. & Ng, V. K. (1993). Measuring and Testing the Impact of News on Volatility. Journal of Finance, 48(5), 1749–1778. DOI 10.2307/2329066.
   - Scilit (vol 48 issue 5, pp. 1749–1778, DOI 10.2307/2329066): https://scilit.com/publications/465a65453a2dc879a110379c9e5edefe
   - EconPapers (authors Robert Engle, Victor K. Ng; abstract: news impact curve, daily Japanese stock returns, GJR best parametric model, EGARCH captures most asymmetry but conditional variance too variable): https://econpapers.repec.org/RePEc:bla:jfinan:v:48:y:1993:i:5:p:1749-78

Numbers checked in Python (alpha=0.02, gamma=0.12, beta=0.90, long-run vol 20%): p = 0.98; half-life 34.3 days; next-day vol after z=−2: 24.33% (σ² = 1.48V); after z=+2: 20.00%; symmetric GARCH alpha=0.08, beta=0.90: 22.27% either way. Simulation (2M steps, normal z) long-run vol 19.85%, consistent with V. E|z| = √(2/π) ≈ 0.798 for normal z.
