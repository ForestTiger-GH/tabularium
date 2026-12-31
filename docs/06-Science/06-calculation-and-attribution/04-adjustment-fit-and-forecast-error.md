# Why a better fit can give a worse forecast

A model can fit the history more closely and miss every subsequent observation by more. An adjusted growth rate can even change sign when later data arrive. Both effects matter when a reader asks what an analyst could have known at a particular date.

The first example is a reproducible fictional forecast in millions of currency units. The second reports a bounded seasonal adjustment experiment on lending. Neither establishes the superiority of a particular forecasting or adjustment method.

## Contents

1. Reproduce two fits on the same eight observations.
2. Compare the forecasts with a fixed baseline.
3. Identify which observations actually enter each calculation.
4. Understand how seasonal adjustment can change past answers.

## 1. Two models and eight observations

Suppose an August analyst knows the first eight monthly values of a flow **Y**, an activity index **X** and a survey balance **Z**. At the end of August the analyst supplies two more months of index and survey values as a scenario. The last two actual flows are revealed later.

| Month | Flow Y | Index X | Balance Z | Fitted using X | Fitted using X and Z |
| --- | ---: | ---: | ---: | ---: | ---: |
| January | 13 | 1 | 1 | 12 | 13 |
| February | 13 | 2 | −1 | 14 | 13 |
| March | 15 | 3 | 0 | 16 | 16 |
| April | 19 | 4 | 0 | 18 | 18 |
| May | 21 | 5 | 0 | 20 | 20 |
| June | 21 | 6 | 0 | 22 | 22 |
| July | 23 | 7 | −1 | 24 | 23 |
| August | 27 | 8 | 1 | 26 | 27 |
| September | Later | 9 | 1 | — | — |
| October | Later | 10 | 1 | — | — |

The first least-squares fit with an intercept gives **10 + 2X**. The second gives **10 + 2X + Z**. To verify the coefficients, subtract each variable's training mean. The means of X, Z and Y are 4.5, 0 and 19. The centred X and Z have a cross-product sum of zero. Their squared lengths are 42 and 4, and their cross-product sums with centred Y are 84 and 4. Hence the slopes are 84 / 42 = 2 and 4 / 4 = 1. The intercept is 19 − 2 × 4.5 = 10.

The total squared deviation of Y from 19 is 176. The sums of squared residuals fall from 8 to 4. Subtracting each residual sum divided by 176 from one gives **R² of 0.9545 and 0.9773**. The second specification can always reproduce the first by setting the new coefficient to zero. Improving this measure of fit on the same observations therefore sets a low bar.

The fitted X coefficient describes two million per index point holding Z fixed in the second model. It does not show what an intervention would cause. The intercept refers to an index of zero outside the observed range. Even the September scenario of nine already extends beyond the largest fitted X.

## 2. A test the second model loses

September and October outcomes arrive at 26 and 25. For the simplest alternative, carry the last observed August value of 27 into **both** months. Updating it with the September outcome before scoring October would give the baseline an extra month of information.

| August forecast | September | October | Errors, actual less forecast | Mean absolute error | Root mean squared error |
| --- | ---: | ---: | --- | ---: | ---: |
| X alone | 28 | 30 | −2, −5 | 3.5 | 3.8079 |
| X and Z | 29 | 31 | −3, −6 | 4.5 | 4.7434 |
| Last observation | 27 | 27 | −1, −2 | 1.5 | 1.5811 |

For the first model the mean absolute error is (2 + 5) / 2. The root mean squared error is the square root of (4 + 25) / 2. The latter gives larger misses more influence. Both measures here have the same unit as Y. A percentage error would be undefined for a zero outcome and unstable near zero.

The additional factor improves training fit and worsens both forecasts. The simple baseline has the smallest errors in this pair. Two observations cannot establish durable superiority. Before either actual arrives there is no measured forecast error. With one available, a check can cover only that one month. An in-sample residual answers a different question.

## 3. One calendar can support several samples

A chart can show the full calendar, preserving gaps. A regression needs complete rows for the variables it uses. A forecast needs predictors available or explicitly assumed at the forecast origin. A score needs matched outcomes. All four selections can differ.

- If Z becomes available only in March, the expanded model loses January and February. Over March through August alone, R² is about 0.9257 for X and 0.9500 for X with Z. Comparing 0.9500 directly with the old eight-month 0.9545 would give the wrong impression about adding Z.
- If July's Y is missing, the preceding visible value for August is June's 21. The difference of six spans two months. A July zero would instead imply a decline of 100% in July and undefined percentage growth in August. Substituting zero for the gap invents a history.
- If the August flow of 27 first becomes public in September and is revised to 28 in October, neither reading supports an August forecast using that flow. A retrospective fit on the latest series can still be described as such.

A lag can require observations before the nominal sample. August's one-month lag of a monthly growth rate needs June and July. For a fitted transformation the dependency can extend across the entire estimation window. Using the full sample to centre the first eight observations after September and October arrive changes the mean from 19 to 20.3. August's deviation drops from 8 to 6.7. Even this elementary transformation can leak later information into an earlier estimate.

## 4. The value of a month can depend on later months

Seasonal adjustment estimates recurring variation under a chosen model. Changing the calendar, exceptional-event assumptions or estimation window can change a past adjusted value while every raw value for that month stays fixed.

A comparison used 82 positive monthly amounts of national corporate lending from January 2020 through October 2026. A logarithmic seasonal model with one ordinary and one seasonal difference and moving-average terms of order one at each frequency was fitted to the monthly series. The two baseline decompositions used no automatic intervention search or fitted trading-day regressors. October's raw amount was 7,975,516 million roubles.

| October reading | Amount in millions | Change from September |
| --- | ---: | ---: |
| Unadjusted | 7,975,516 | +4.077% |
| X-11 estimate for the total | 6,597,617 | −6.679% |
| SEATS estimate for the total | 6,888,318 | −3.176% |

**Order of operations.** Summing the separately adjusted currency components gave 6,607,046 under X-11 and 6,925,582 under SEATS. Over the 82 months the median absolute difference, measured as 100 times the absolute deviation of the direct-to-summed ratio from one, was 0.670% and 0.535%, respectively. An independently fitted quarterly estimate can likewise differ from the sum of adjusted months. Direct adjustment targets the aggregate's behaviour. Summing adjusted components can preserve an intended accounting identity but depends on the quality and coverage of the component fits.

**Availability of later evidence.** Under the X-11 specification, July 2025 growth estimated at that endpoint was +0.316%. Three further observations changed the estimate for July to −0.512%. Six further observations gave −0.903%. The later estimates have different information sets. Reopening the original interpretation needs the estimate available then or an adequately preserved reconstruction.

**Limits of the trial.** Both baseline fits reported convergence. Spectral diagnostics still flagged trading-day effects. A diagnostic requiring a longer residual history was unavailable. The actual forecast extension under SEATS reached 36 months despite a request for twelve. A short series, an untested holiday calendar and a different treatment of a shock can all change the result. A credible comparison therefore identifies the actual settings, data vintage, diagnostic coverage and revision policy. Agreement on the sign of one estimate is insufficient grounds for switching methods or declaring a stable trend.
