# MODULE 5 - SCIPY AND STATSMODELS COMPLETE EXAM CHEAT SHEET
# Based on the Module 5 PPT and Experiment 11/12 topics covered in theory.
# Comments explain what each line/function does.
# Note: This sheet focuses on theory and code patterns; practical experiment steps can be added separately.

# ============================================================
# 1. INSTALLATION AND IMPORTS
# ============================================================

# Install libraries in terminal:
# pip install numpy scipy statsmodels pandas matplotlib

import numpy as np
import pandas as pd
import scipy
from scipy import linalg, stats, special, ndimage
import statsmodels.api as sm

# Import specific Statsmodels functions when needed:
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import acf, pacf, adfuller
from statsmodels.tsa.ar_model import AutoReg
from statsmodels.tsa.arima.model import ARIMA


# ============================================================
# 2. SCIPY INTRODUCTION
# ============================================================

# SciPy is an open-source scientific computing library built on NumPy.
# NumPy provides arrays; SciPy provides advanced scientific functions.

# Important SciPy sub-packages:
# scipy.linalg  -> Linear algebra and matrix operations
# scipy.stats   -> Statistics and hypothesis testing
# scipy.special -> Advanced mathematical functions
# scipy.ndimage -> Image processing
# scipy.optimize -> Optimization
# scipy.integrate -> Integration
# scipy.signal  -> Signal processing

print(scipy.__version__)  # Displays installed SciPy version


# ============================================================
# 3. SCIPY LINEAR ALGEBRA - scipy.linalg
# ============================================================

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
b = np.array([5, 11])

linalg.det(A)          # Determinant of matrix A
linalg.inv(A)          # Inverse of A; A must be invertible
linalg.solve(A, b)     # Solves A*x = b directly
linalg.eig(A)          # Eigenvalues and eigenvectors
linalg.eigvals(A)      # Only eigenvalues
linalg.svd(A)          # Singular Value Decomposition
linalg.norm(A)         # Matrix/vector norm
linalg.lu(A)           # LU decomposition
linalg.qr(A)           # QR decomposition
linalg.cholesky(A)     # Cholesky decomposition; matrix must be symmetric positive definite

# Prefer solve(A, b) over inv(A) @ b when solving a linear system.


# ============================================================
# 4. DESCRIPTIVE STATISTICS - scipy.stats
# ============================================================

data = np.array([10, 20, 20, 30, 40])

np.mean(data)                         # Mean
np.median(data)                       # Median
stats.mode(data, keepdims=True)       # Mode and count
np.var(data)                          # Population variance (ddof=0)
np.var(data, ddof=1)                  # Sample variance
np.std(data, ddof=1)                  # Sample standard deviation
stats.skew(data)                      # Skewness
stats.kurtosis(data)                  # Excess kurtosis by default; normal distribution = 0
stats.describe(data)                  # Count, min/max, mean, variance, skewness, kurtosis
stats.rankdata(data)                  # Ranks values; ties receive average ranks
np.percentile(data, 50)               # 50th percentile
stats.zscore(data)                    # Standardized scores (z-scores)

# For current SciPy, mode returns a result object:
mode_result = stats.mode(data, keepdims=True)
mode_value = mode_result.mode[0]
mode_count = mode_result.count[0]


# ============================================================
# 5. HYPOTHESIS TESTING - BASIC RULE
# ============================================================

# H0 = Null hypothesis; default/no-effect/assumed condition.
# H1 = Alternative hypothesis; evidence against H0.
# p-value = How unusual the observed result (or more extreme) is if H0 is true.
# If p-value < 0.05: reject H0.
# If p-value >= 0.05: fail to reject H0.
# Do not say that H0 is proven true.


# ============================================================
# 6. NORMALITY TESTS
# ============================================================

# H0 for these normality tests: data comes from a normal distribution.

stats.shapiro(data)       # Shapiro-Wilk normality test
stats.normaltest(data)    # D'Agostino-Pearson K-squared test
stats.anderson(data)      # Anderson-Darling test; compare statistic with critical values
stats.kstest(data, 'norm')  # One-sample KS test against a specified distribution

# KS caution: the standard one-sample KS p-value is not directly valid
# when distribution parameters are estimated from the same sample.


# ============================================================
# 7. HOMOGENEITY OF VARIANCE
# ============================================================

group1 = [10, 12, 13, 15, 16]
group2 = [11, 12, 14, 15, 17]
group3 = [9, 11, 12, 14, 15]

stats.levene(group1, group2, group3)      # Tests equality of variances; more robust
stats.bartlett(group1, group2, group3)    # Tests equality of variances; sensitive to non-normality

# H0: group variances are equal.
# p < 0.05: evidence that at least one variance differs.


# ============================================================
# 8. CORRELATION
# ============================================================

x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 6]

stats.pearsonr(x, y)    # Pearson linear correlation and p-value
stats.spearmanr(x, y)   # Spearman rank correlation and p-value
stats.kendalltau(x, y)  # Kendall rank correlation and p-value

# Pearson: linear relationship; commonly used for continuous, approximately normal data.
# Spearman: rank/monotonic relationship; useful for ordinal or non-normal data.
# Kendall: rank-based association, often useful for smaller samples or many ties.


# ============================================================
# 9. CHI-SQUARE TEST
# ============================================================

# Example contingency table: rows = categories of variable 1; columns = variable 2.
observed = np.array([[20, 10], [15, 25]])

chi2, p, dof, expected = stats.chi2_contingency(observed)

print("Chi-square statistic =", chi2)
print("p-value =", p)
print("Degrees of freedom =", dof)
print("Expected frequencies:")
print(expected)

# H0: the two categorical variables are independent.
# Degrees of freedom = (number of rows - 1) * (number of columns - 1).
# For small 2x2 tables with low expected counts, consider Fisher's exact test:
stats.fisher_exact(observed)


# ============================================================
# 10. PARAMETRIC TESTS
# ============================================================

sample = [12, 14, 15, 16, 18]
before = [10, 12, 14, 13, 15]
after = [12, 13, 16, 15, 18]
group_a = [10, 12, 13, 14]
group_b = [15, 16, 17, 18]

stats.ttest_1samp(sample, popmean=15)        # One-sample t-test
stats.ttest_ind(group_a, group_b)           # Independent two-sample t-test
stats.ttest_ind(group_a, group_b, equal_var=False)  # Welch's t-test
stats.ttest_rel(before, after)              # Paired t-test
stats.f_oneway(group_a, group_b, sample)    # One-way ANOVA

# One-sample: sample mean vs a known/hypothesized population mean.
# Independent: compare means of two independent groups.
# Paired: compare two related measurements, e.g. before and after.
# One-way ANOVA: compare means across 3 or more independent groups.
# ANOVA H0: all group means are equal.
# Significant ANOVA does not identify which groups differ; use a suitable post-hoc test.


# ============================================================
# 11. NON-PARAMETRIC TESTS
# ============================================================

stats.kstest(data, 'norm')                 # One-sample KS distribution test
stats.ks_2samp(group_a, group_b)           # Two-sample KS test
stats.mannwhitneyu(group_a, group_b)       # Two independent groups; rank-based
stats.wilcoxon(before, after)              # Paired observations; signed-rank test
stats.kruskal(group_a, group_b, sample)    # 3+ independent groups; rank-based

# Independent t-test counterpart -> Mann-Whitney U.
# Paired t-test counterpart -> Wilcoxon signed-rank.
# One-way ANOVA counterpart -> Kruskal-Wallis.
# One-sample KS is a distribution comparison, not a direct one-sample mean test.


# ============================================================
# 12. QUICK TEST-SELECTION GUIDE
# ============================================================

# Test normality:
# stats.shapiro(data)
#
# Compare two independent means:
# stats.ttest_ind(a, b)
#
# Compare two paired means:
# stats.ttest_rel(before, after)
#
# Compare one sample mean with a fixed value:
# stats.ttest_1samp(data, popmean=value)
#
# Compare 3+ independent means:
# stats.f_oneway(a, b, c)
#
# Compare two independent groups without parametric assumptions:
# stats.mannwhitneyu(a, b)
#
# Compare paired groups without parametric assumptions:
# stats.wilcoxon(before, after)
#
# Compare 3+ independent groups without parametric assumptions:
# stats.kruskal(a, b, c)
#
# Test association between categorical variables:
# stats.chi2_contingency(table)
#
# Test equality of variances:
# stats.levene(a, b, c)


# ============================================================
# 13. SCIPY SPECIAL FUNCTIONS - scipy.special
# ============================================================

special.gamma(5)          # Gamma function; for positive integer n, gamma(n) = (n-1)!
special.factorial(5)      # Factorial: 5! = 120
special.comb(5, 2)        # Combinations: choose 2 from 5
special.perm(5, 2)        # Permutations: arrange 2 from 5
special.exp10(2)          # 10**2
special.exp2(3)           # 2**3
special.log1p(0.5)        # log(1 + x), accurate for small x
special.cbrt(27)          # Cube root
special.erf(1)            # Error function
special.jv(0, 1)          # Bessel function of the first kind, order 0


# ============================================================
# 14. IMAGE PROCESSING - scipy.ndimage
# ============================================================

import matplotlib.pyplot as plt
from scipy import datasets

image = datasets.ascent()                 # Sample grayscale image
plt.imshow(image, cmap='gray')
plt.axis('off')
plt.show()

ndimage.rotate(image, 45)                 # Rotate image by 45 degrees
ndimage.gaussian_filter(image, sigma=2)   # Gaussian blur
ndimage.median_filter(image, size=3)      # Median filter; removes salt-and-pepper noise
ndimage.uniform_filter(image, size=3)     # Uniform/average filter
ndimage.sobel(image, axis=0)              # Sobel edge response along axis 0
ndimage.sobel(image, axis=1)              # Sobel edge response along axis 1
np.flip(image, axis=0)                    # Flip vertically
np.flip(image, axis=1)                    # Flip horizontally

# Crop using array slicing:
cropped = image[50:200, 50:200]

# Connected-component labelling on a binary image:
binary = image > 128
labels, number_of_features = ndimage.label(binary)

# RGB to grayscale (if image is RGB):
# gray = np.mean(rgb_image, axis=2)
# For accurate luminance conversion, use weighted RGB coefficients instead.


# ============================================================
# 15. STATSMODELS INTRODUCTION
# ============================================================

# Statsmodels is used for classical statistical modelling:
# regression, hypothesis testing, and time-series analysis.
# scipy.stats is commonly used for individual statistical tests.
# Statsmodels fits full statistical models and provides detailed summaries.
# Time-series tools are in statsmodels.tsa.


# ============================================================
# 16. TIME SERIES BASICS
# ============================================================

# A time series is a sequence of observations recorded in time order.
# Examples: monthly sales, daily temperature, stock prices.
#
# Four components:
# Trend      -> Long-term direction.
# Seasonality -> Repeating pattern with a fixed period.
# Cyclic      -> Longer-term cycles without a fixed period.
# Residual    -> Remaining random/unexplained variation.


# ============================================================
# 17. CREATE A TIME SERIES WITH PANDAS
# ============================================================

n = 48
t = np.arange(n)

trend = 200 + 3 * t
season = 20 * np.sin(2 * np.pi * t / 12)
noise = np.random.normal(0, 5, n)

sales = trend + season + noise

dates = pd.date_range('2021-01-01', periods=n, freq='MS')
ts = pd.Series(sales, index=dates)

print(ts.head(6).round(2))

# freq='MS' means month-start frequency.
# n=48 means 48 monthly observations (4 years).


# ============================================================
# 18. MOVING AVERAGE / ROLLING MEAN
# ============================================================

moving_avg = ts.rolling(window=3).mean()
print(moving_avg.head(6).round(2))

# window=3 calculates the mean of each group of 3 consecutive observations.
# The first two values are NaN because 3 observations are needed.


# ============================================================
# 19. TIME SERIES DECOMPOSITION
# ============================================================

result = seasonal_decompose(ts, model='additive', period=12)

decomp_df = pd.DataFrame({
    'observed': result.observed,
    'trend': result.trend,
    'seasonal': result.seasonal,
    'resid': result.resid
})

print(decomp_df.dropna().head(5).round(2))

# observed = original series.
# trend = long-term direction.
# seasonal = repeating seasonal pattern.
# resid = remaining variation.
# Additive model: observed = trend + seasonal + residual.
# period=12 means the seasonal pattern repeats every 12 observations.
# dropna() removes rows with missing component values, often at the edges.


# ============================================================
# 20. ACF AND PACF
# ============================================================

acf_vals = acf(ts, nlags=5)
pacf_vals = pacf(ts, nlags=5)

for lag in range(6):
    print("lag", lag, "ACF =", acf_vals[lag], "PACF =", pacf_vals[lag])

# ACF = correlation with lagged versions of the series.
# PACF = correlation at a lag after accounting for shorter intermediate lags.
# PACF cutoff can help identify AR order p.
# ACF cutoff can help identify MA order q.
# Slowly decaying ACF can indicate non-stationarity.
# These are identification guidelines, not guaranteed rules.


# ============================================================
# 21. STATIONARITY AND DIFFERENCING
# ============================================================

# Stationary series: mean, variance, and autocorrelation remain stable over time.
# ARMA-family models generally require stationary data.
# Differencing: subtract previous observation from current observation.

difference = ts.diff()
print(difference.head())

# First difference: x[t] - x[t-1].
# d=1 in ARIMA means one round of differencing.


# ============================================================
# 22. AUGMENTED DICKEY-FULLER (ADF) TEST
# ============================================================

result = adfuller(ts)

print("ADF Statistic =", result[0])
print("p-value =", result[1])

print("Critical Values:")
for k, v in result[4].items():
    print(k, ":", v)

# H0: the series has a unit root (is non-stationary).
# H1: the series does not have a unit root.
# p-value < 0.05 -> reject H0; conclude stationary.
# p-value >= 0.05 -> fail to reject H0; insufficient evidence of stationarity.
# Do not say that H0 is proven true.


# ============================================================
# 23. AR, MA, ARMA AND ARIMA - DEFINITIONS
# ============================================================

# AR(p): uses p previous observations.
# MA(q): uses q previous forecast errors/residuals.
# ARMA(p,q): combines AR and MA; requires stationary data.
# ARIMA(p,d,q): includes differencing to handle non-stationary data.
#
# p = number of AR terms.
# d = number of differencing operations.
# q = number of MA terms.
#
# AR -> previous values.
# MA -> previous errors.
# ARMA -> AR + MA.
# ARIMA -> AR + differencing + MA.
#
# Important: MA here is not the same as pandas rolling mean.


# ============================================================
# 24. FIT AN AR MODEL
# ============================================================

ar_model = AutoReg(ts, lags=2).fit()
print(ar_model.params.round(4))

# AutoReg fits an autoregressive model.
# lags=2 means AR(2).
# params displays estimated coefficients.
# AR models are generally applied to stationary series.


# ============================================================
# 25. FIT AN MA MODEL
# ============================================================

ma_model = ARIMA(ts, order=(0, 0, 2)).fit()
print(ma_model.params.round(4))

# order=(p,d,q) = (0,0,2).
# p=0 -> no AR terms.
# d=0 -> no differencing.
# q=2 -> two MA terms.
# Therefore this is MA(2).


# ============================================================
# 26. FIT AN ARMA MODEL
# ============================================================

arma_model = ARIMA(ts, order=(2, 0, 2)).fit()
print(arma_model.params.round(4))

# order=(2,0,2) means ARMA(2,2).
# p=2 -> two AR terms.
# d=0 -> no differencing.
# q=2 -> two MA terms.
# The series should already be stationary.


# ============================================================
# 27. FIT AN ARIMA MODEL
# ============================================================

arima_model = ARIMA(ts, order=(1, 1, 1)).fit()
print(arima_model.summary().tables[1])

# order=(1,1,1) means ARIMA(1,1,1).
# p=1 -> one AR term.
# d=1 -> one round of differencing.
# q=1 -> one MA term.
# summary() gives the model report.
# tables[1] selects the coefficient table.


# ============================================================
# 28. FORECAST FUTURE VALUES
# ============================================================

forecast = arima_model.forecast(steps=6)
print(forecast.round(2))

# steps=6 predicts the next 6 periods.
# If ts is monthly, this predicts the next 6 months.


# ============================================================
# 29. AR / MA / ARMA / ARIMA ORDER QUICK LOOKUP
# ============================================================

# AR(2)       -> ARIMA order=(2, 0, 0)
# MA(2)       -> ARIMA order=(0, 0, 2)
# ARMA(2,2)   -> ARIMA order=(2, 0, 2)
# ARIMA(1,1,1)-> ARIMA order=(1, 1, 1)


# ============================================================
# 30. IMPORTANT OUTPUT PARAMETERS
# ============================================================

# const  -> constant/intercept.
# ar.L1  -> AR coefficient at lag 1.
# ar.L2  -> AR coefficient at lag 2.
# ma.L1  -> MA coefficient at lag 1.
# ma.L2  -> MA coefficient at lag 2.
# sigma2 -> estimated variance of model errors.
#
# In a model summary:
# coef    -> estimated coefficient.
# std err -> standard error.
# z       -> z-statistic.
# P>|z|   -> p-value for coefficient.
# [0.025, 0.975] -> 95% confidence interval.


# ============================================================
# 31. COMMON EXAM DIFFERENCES / TRAPS
# ============================================================

# scipy.stats is mainly for statistical tests and descriptive statistics.
# statsmodels is for fitting statistical models and time-series modelling.
#
# scipy.linalg.solve(A,b) solves A*x=b.
# linalg.inv(A) calculates the inverse matrix.
#
# Population variance: np.var(x) uses ddof=0.
# Sample variance: np.var(x, ddof=1).
#
# stats.kurtosis() returns excess kurtosis by default.
# A normal distribution has excess kurtosis 0.
#
# Levene is more robust to non-normality than Bartlett.
#
# Independent groups -> independent t-test / Mann-Whitney.
# Paired measurements -> paired t-test / Wilcoxon.
# 3+ independent groups -> one-way ANOVA / Kruskal-Wallis.
#
# ADF H0 is NON-STATIONARY (unit root).
# p < 0.05 -> reject H0 -> evidence for stationarity.
#
# ACF helps with q; PACF helps with p (guidelines).
# ARIMA order is always written as (p,d,q).
# MA model in ARIMA form uses p=0 and d=0.
# ARMA model in ARIMA form uses d=0.
# Forecast steps specify how many future periods to predict.


# ============================================================
# 32. ONE-MINUTE REVISION
# ============================================================

# SCIPY:
# linalg -> matrix calculations.
# stats -> descriptive statistics and hypothesis tests.
# special -> advanced mathematical functions.
# ndimage -> image processing.
#
# STATSMODELS:
# Time series -> observations in time order.
# Trend -> long-term direction.
# Seasonality -> fixed repeating pattern.
# Cyclic -> longer-term non-fixed cycles.
# Residual -> unexplained variation.
# Decomposition -> seasonal_decompose().
# Stationarity -> stable mean, variance, autocorrelation.
# ADF -> adfuller(); H0 = non-stationary.
# ACF -> overall lag correlation.
# PACF -> partial lag correlation.
# AR -> previous values.
# MA -> previous errors.
# ARMA -> AR + MA.
# ARIMA -> AR + differencing + MA.
# Fit -> .fit()
# Forecast -> .forecast(steps=n)
