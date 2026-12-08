# SCIPY COMPLETE EXAM CHEAT SHEET
# S.Y. B.Tech Python Programming
# Based on Module 5 SciPy PPT (SciPy sections) + Experiment 11 manual.
# Covers: SciPy ecosystem, linalg, stats, special, ndimage.
# Statsmodels and time-series topics are intentionally excluded.

# ============================================================
# 0. INTRODUCTION, INSTALLATION AND IMPORTS
# ============================================================

# SciPy = Scientific Python. Open-source scientific computing library built on NumPy.
# Main sub-packages in this course:
# scipy.linalg   -> linear algebra
# scipy.stats    -> descriptive statistics, probability and hypothesis tests
# scipy.special  -> advanced mathematical functions
# scipy.ndimage  -> multidimensional image processing
# Other examples: optimize (optimisation), integrate (integration), signal (signal processing).

# Install once in terminal:
# pip install scipy

# Recommended imports:
import numpy as np
import pandas as pd
from scipy import linalg, stats, special, ndimage

# Optional:
import scipy
print(scipy.__version__)


# ============================================================
# 1. SCIPY.LINALG - LINEAR ALGEBRA
# ============================================================

import numpy as np
from scipy import linalg

A = np.array([[2, 1],
              [1, 3]])
b = np.array([8, 13])

# Determinant of a square matrix:
print(linalg.det(A))

# Inverse (matrix must be square and non-singular):
print(linalg.inv(A))

# Solve the system Ax = b. Prefer solve() over inv(A) @ b:
x = linalg.solve(A, b)
print(x)
print(A @ x)                 # Verify: result should equal b

# Eigenvalues and corresponding eigenvectors:
eigenvalues, eigenvectors = linalg.eig(A)
print(eigenvalues)
print(eigenvectors)

# Eigenvalues only:
print(linalg.eigvals(A))

# Singular Value Decomposition: A = U @ Sigma @ Vt
U, s, Vt = linalg.svd(A)
print(U, s, Vt)

# Vector / matrix norm:
v = np.array([3, 4])
print(linalg.norm(v))        # Euclidean norm = 5
print(linalg.norm(A))        # Default matrix norm = Frobenius norm

# LU decomposition: A = P @ L @ U
P, L, U = linalg.lu(A)
print(P, L, U)

# QR decomposition: A = Q @ R
Q, R = linalg.qr(A)
print(Q, R)

# Cholesky decomposition for symmetric positive-definite (SPD) matrix:
# With lower=True, A = L @ L.T
L = linalg.cholesky(A, lower=True)
print(L)

# LINALG QUICK TABLE:
# linalg.det(A)       -> determinant
# linalg.inv(A)       -> inverse
# linalg.solve(A,b)   -> solve Ax=b
# linalg.eig(A)       -> eigenvalues + eigenvectors
# linalg.eigvals(A)   -> eigenvalues only
# linalg.svd(A)       -> singular value decomposition
# linalg.norm(v)      -> vector/matrix norm
# linalg.lu(A)        -> P, L, U decomposition
# linalg.qr(A)        -> Q, R decomposition
# linalg.cholesky(A)  -> Cholesky decomposition (SPD matrix)


# ============================================================
# 2. SCIPY.STATS - DESCRIPTIVE STATISTICS
# ============================================================

import numpy as np
from scipy import stats

data = np.array([12, 15, 14, 10, 18, 20, 17, 15, 15, 22])

# Central tendency:
print(np.mean(data))         # Mean / average
print(np.median(data))       # Median / middle value
m = stats.mode(data, keepdims=True)
print(m.mode[0])             # Mode / most frequent value
print(m.count[0])            # Frequency of mode

# Dispersion:
print(np.var(data, ddof=1))  # Sample variance
print(np.std(data, ddof=1))  # Sample standard deviation
# ddof=1 -> sample; ddof=0 (NumPy default) -> population.

# Shape:
print(stats.skew(data))      # Skewness / asymmetry
# Approximately 0 = symmetric; positive = right-skew; negative = left-skew.
print(stats.kurtosis(data))  # Kurtosis / tail weight
# SciPy default is Fisher/excess kurtosis; normal distribution = 0.

# One-shot summary:
d = stats.describe(data)
print(d.nobs)                # Number of observations
print(d.minmax)              # (minimum, maximum)
print(d.mean)
print(d.variance)
print(d.skewness)
print(d.kurtosis)

# Ranking (smallest value gets rank 1; ties get average rank):
ranks = stats.rankdata(data)
print(ranks)

# Percentiles:
print(np.percentile(data, 25))  # 25th percentile
print(np.percentile(data, 75))  # 75th percentile

# Z-score: standardises values (approximately mean 0, std 1):
z = stats.zscore(data)
print(z)
# z = (value - mean) / standard deviation

# DESCRIPTIVE QUICK TABLE:
# np.mean(data)           -> mean
# np.median(data)         -> median
# stats.mode(data)        -> mode
# np.var(data, ddof=1)    -> sample variance
# np.std(data, ddof=1)    -> sample standard deviation
# stats.skew(data)        -> skewness
# stats.kurtosis(data)    -> excess kurtosis by default
# stats.describe(data)    -> count, min/max, mean, variance, skew, kurtosis
# stats.rankdata(data)    -> ranks
# np.percentile(data,q)   -> percentile
# stats.zscore(data)      -> z-scores


# ============================================================
# 3. HYPOTHESIS TESTING - HOW TO INTERPRET p-VALUE
# ============================================================

# H0 = Null hypothesis: usually no difference / no association / assumption holds.
# H1 = Alternative hypothesis: difference / association / assumption does not hold.
# Common significance level: alpha = 0.05.
#
# p < 0.05  -> reject H0; statistically significant evidence against H0.
# p >= 0.05 -> fail to reject H0; insufficient evidence against H0.
#
# IMPORTANT:
# p >= 0.05 does NOT prove H0 is true.
# p-value is NOT the probability that H0 is true.
# Interpret the result in the context of the actual question.


# ============================================================
# 4. TESTING NORMALITY
# ============================================================

# Normality tests check whether data is consistent with a normal distribution.
# Use visual checks (histogram / Q-Q plot) as well as formal tests.

# 1. Shapiro-Wilk:
# H0: sample comes from a normally distributed population.
# PPT highlights small-to-moderate samples (n < 50).
stat, p = stats.shapiro(data)
print(stat, p)
if p > 0.05:
    print("Fail to reject H0: no significant evidence against normality")
else:
    print("Reject H0: evidence data is not normally distributed")

# 2. Anderson-Darling:
# Returns a statistic and critical values, not one ordinary p-value.
result = stats.anderson(data, dist='norm')
print(result.statistic)
print(result.critical_values)
print(result.significance_level)
# At selected significance level:
# statistic > critical value -> reject normality H0.
# statistic <= critical value -> fail to reject normality H0.

# 3. D'Agostino-Pearson K-squared:
# Combines skewness and kurtosis.
stat, p = stats.normaltest(data)
print(stat, p)

# 4. One-sample Kolmogorov-Smirnov:
# Compares empirical sample distribution with a specified theoretical distribution.
stat, p = stats.kstest(
    data, 'norm',
    args=(np.mean(data), np.std(data))
)
print(stat, p)

# NORMALITY QUICK TABLE:
# stats.shapiro(x)           -> Shapiro-Wilk; small/moderate samples
# stats.anderson(x,'norm')   -> Anderson-Darling; compare critical values
# stats.normaltest(x)        -> D'Agostino K^2; skew + kurtosis
# stats.kstest(x,'norm',...) -> one-sample distribution comparison
#
# Technical caution: estimating normal mean/std from the SAME sample and then
# using the ordinary KS p-value is not properly calibrated in the usual way.
# For a standard normality check, Shapiro-Wilk is a better default.


# ============================================================
# 5. HOMOGENEITY OF VARIANCE
# ============================================================

# Homogeneity = different groups have approximately equal variances.
# It is an assumption for standard pooled independent t-test and one-way ANOVA.

g1 = np.array([23, 25, 21, 22, 24])
g2 = np.array([30, 32, 29, 35, 31])
g3 = np.array([20, 19, 22, 21, 18])

# Levene's test:
# H0: all groups have equal variances.
# Recommended default; robust when data is not perfectly normal.
stat, p = stats.levene(g1, g2, g3)
print(stat, p)

# Bartlett's test:
# H0: all groups have equal variances.
# More powerful if groups are normal, but sensitive to non-normality.
stat, p = stats.bartlett(g1, g2, g3)
print(stat, p)

# For either test:
# p > 0.05 -> fail to reject equal-variance H0.
# p < 0.05 -> reject equal-variance H0; evidence of unequal variances.

# If variances are unequal for two independent groups, use Welch's t-test:
stat, p = stats.ttest_ind(g1, g2, equal_var=False)

# QUICK CHOICE:
# Data may be non-normal -> Levene.
# Data is approximately normal -> Bartlett can be used.
# Unequal variances for independent t-test -> equal_var=False (Welch).


# ============================================================
# 6. CORRELATION ANALYSIS
# ============================================================

# Correlation measures strength and direction of association.
# Coefficient ranges from -1 to +1.
# Positive -> variables tend to increase together.
# Negative -> one tends to decrease as the other increases.
# Near 0 -> weak/no linear or monotonic association, depending on method.
#
# PPT's rough guide:
# |r| > 0.7       -> strong
# 0.3 < |r| < 0.7 -> moderate
# |r| < 0.3       -> weak
# These are rough guidelines, not universal cut-offs.

x = np.array([10, 12, 14, 16, 18, 20])
y = np.array([15, 18, 20, 24, 27, 30])

# Pearson: linear correlation; continuous variables and suitable assumptions.
r, p = stats.pearsonr(x, y)
print("Pearson r:", r, "p-value:", p)

# Spearman: rank-based; monotonic relationship, not necessarily linear.
rho, p = stats.spearmanr(x, y)
print("Spearman rho:", rho, "p-value:", p)

# Kendall: compares concordant and discordant rank pairs;
# useful for ordinal data, small samples or tied ranks.
tau, p = stats.kendalltau(x, y)
print("Kendall tau:", tau, "p-value:", p)

# CORRELATION QUICK TABLE:
# stats.pearsonr(x,y)  -> linear correlation
# stats.spearmanr(x,y) -> rank-based monotonic correlation
# stats.kendalltau(x,y)-> rank association using concordant/discordant pairs
# All return coefficient + p-value.
# Correlation does NOT prove causation.


# ============================================================
# 7. CHI-SQUARE TEST OF INDEPENDENCE
# ============================================================

# Used for TWO CATEGORICAL variables.
# Input: contingency table of observed frequencies.
# H0: variables are independent (no association).
# H1: variables are associated.
# Expected cell counts should generally be >= 5 in most cells.

observed = np.array([[20, 15],
                     [10, 25]])

chi2, p, dof, expected = stats.chi2_contingency(observed)
print("Chi-square:", chi2)
print("p-value:", p)
print("Degrees of freedom:", dof)
print("Expected frequencies:")
print(expected)

# Degrees of freedom:
# dof = (number of rows - 1) * (number of columns - 1)

# With Pandas:
# contingency = pd.crosstab(df['sex'], df['survived'])
# chi2, p, dof, expected = stats.chi2_contingency(contingency)

# Interpretation:
# p < 0.05  -> reject independence; evidence of association.
# p >= 0.05 -> fail to reject independence; insufficient evidence of association.

# For small 2x2 tables with small expected counts, consider Fisher's exact test:
# odds_ratio, p = stats.fisher_exact(observed)


# ============================================================
# 8. PARAMETRIC TESTS
# ============================================================

# Parametric tests commonly compare population means.
# Common assumptions: independent observations, approximate normality
# of relevant data/residuals, and equal variances for standard pooled tests.
#
# SELECT:
# One sample vs fixed value        -> one-sample t-test
# Two unrelated groups             -> independent t-test
# Same subjects measured twice     -> paired t-test
# Three or more independent groups -> one-way ANOVA

# 1. ONE-SAMPLE T-TEST
# H0: population mean = popmean.
# H1: population mean differs from popmean (two-sided by default).
sample_marks = np.array([68, 72, 75, 70, 78, 74, 71, 69, 73, 76])
stat, p = stats.ttest_1samp(sample_marks, popmean=70)
print("t-statistic:", stat, "p-value:", p)

# 2. INDEPENDENT-SAMPLES T-TEST
# Two separate / unrelated groups.
# H0: population means are equal.
classA = np.array([85, 90, 88, 75, 92, 80, 78, 95])
classB = np.array([70, 65, 78, 72, 68, 74, 71, 69])

stat, p = stats.ttest_ind(classA, classB)
print("t-statistic:", stat, "p-value:", p)

# Welch's t-test if group variances are unequal:
stat, p = stats.ttest_ind(classA, classB, equal_var=False)

# 3. PAIRED / DEPENDENT T-TEST
# Same subjects measured twice (before/after or matched pairs).
# H0: mean paired difference = 0.
before = np.array([80, 85, 78, 90, 82, 88, 76, 84])
after  = np.array([85, 89, 80, 93, 88, 90, 79, 87])

stat, p = stats.ttest_rel(before, after)
print("t-statistic:", stat, "p-value:", p)

# 4. ONE-WAY ANOVA
# Three or more independent groups.
# H0: all population means are equal.
# H1: at least one population mean differs.
methodA = np.array([80, 85, 78, 82, 88])
methodB = np.array([75, 79, 74, 77, 76])
methodC = np.array([90, 92, 88, 95, 91])

stat, p = stats.f_oneway(methodA, methodB, methodC)
print("F-statistic:", stat, "p-value:", p)

# Significant ANOVA says at least one group differs.
# It does NOT tell which groups differ. Use a post-hoc test such as Tukey HSD.

# PARAMETRIC QUICK TABLE:
# stats.ttest_1samp(x, popmean) -> sample mean vs fixed value
# stats.ttest_ind(a,b)          -> two independent groups
# stats.ttest_ind(a,b,equal_var=False) -> Welch independent t-test
# stats.ttest_rel(before,after) -> paired measurements
# stats.f_oneway(a,b,c,...)     -> 3+ independent groups


# ============================================================
# 9. NON-PARAMETRIC TESTS
# ============================================================

# Useful when parametric assumptions are unsuitable.
# Many use ranks rather than raw values; often robust to outliers.
# Can be less powerful than parametric tests when parametric assumptions hold.
#
# PPT mapping:
# One-sample t-test  -> one-sample KS (distribution comparison, NOT an exact mean test)
# Independent t-test -> Mann-Whitney U
# Paired t-test      -> Wilcoxon signed-rank
# One-way ANOVA      -> Kruskal-Wallis H

# 1. ONE-SAMPLE KS TEST
# Compares sample distribution with a specified theoretical distribution.
# H0: sample follows the specified distribution.
sample_ks = np.array([2.1, 2.5, 2.3, 2.8, 3.1, 2.9, 2.4, 2.6])
stat, p = stats.kstest(
    sample_ks, 'norm',
    args=(np.mean(sample_ks), np.std(sample_ks))
)
print("KS statistic:", stat, "p-value:", p)
# Distribution names include 'norm' and 'uniform'.
# Caution: if distribution parameters are estimated from the same sample,
# ordinary KS p-values need calibration; use Shapiro for standard normality checks.

# 2. TWO-SAMPLE KS TEST
# Compares distributions of TWO independent samples.
# H0: both samples come from the same distribution.
sampleA = np.array([2.1, 2.5, 2.3, 2.8, 3.1])
sampleB = np.array([3.5, 3.2, 3.8, 3.6, 4.0])
stat, p = stats.ks_2samp(sampleA, sampleB)
print("KS 2-sample statistic:", stat, "p-value:", p)

# 3. MANN-WHITNEY U
# Non-parametric counterpart to independent t-test.
# TWO independent groups; ranks all observations together.
# H0: groups have the same underlying distribution.
groupA = np.array([88, 92, 85, 91, 78])
groupB = np.array([65, 70, 68, 72, 74])
stat, p = stats.mannwhitneyu(groupA, groupB)
print("U statistic:", stat, "p-value:", p)

# 4. WILCOXON SIGNED-RANK
# Non-parametric counterpart to paired t-test.
# TWO related / paired samples.
# H0: median paired difference is zero.
before = np.array([68, 70, 65, 72, 75, 69])
after  = np.array([72, 75, 68, 78, 80, 74])
stat, p = stats.wilcoxon(before, after)
print("Wilcoxon statistic:", stat, "p-value:", p)

# 5. KRUSKAL-WALLIS H
# Non-parametric counterpart to one-way ANOVA.
# THREE OR MORE independent groups; ranks all observations together.
# H0: groups have the same underlying distribution.
g1 = np.array([25, 30, 28, 35, 32])
g2 = np.array([45, 50, 48, 42, 47])
g3 = np.array([20, 22, 18, 25, 21])
stat, p = stats.kruskal(g1, g2, g3)
print("H statistic:", stat, "p-value:", p)

# NON-PARAMETRIC QUICK TABLE:
# stats.kstest(x,'norm',...) -> one sample vs theoretical distribution
# stats.ks_2samp(a,b)        -> compare two independent distributions
# stats.mannwhitneyu(a,b)    -> two independent groups
# stats.wilcoxon(a,b)        -> two paired / related samples
# stats.kruskal(a,b,c,...)   -> 3+ independent groups
#
# Mann-Whitney / Kruskal-Wallis compare distributions/ranks.
# Median interpretation is safest when group distributions have similar shapes.


# ============================================================
# 10. SCIPY.SPECIAL - ADVANCED MATHEMATICAL FUNCTIONS
# ============================================================

from scipy import special

# Fast, vectorised advanced mathematical functions.
# Many accept NumPy arrays and work element-wise.

# Gamma function: for positive integer n, gamma(n) = (n-1)!
print(special.gamma(5))       # 24.0 = 4!

# Factorial:
print(special.factorial(5))   # 120.0 = 5!

# Difference:
# gamma(5) = 4! = 24
# factorial(5) = 5! = 120

# Combinations: order does NOT matter; selection.
# nCk = n! / (k! * (n-k)!)
print(special.comb(10, 3))    # 120

# Permutations: order DOES matter; arrangement.
# nPk = n! / (n-k)!
print(special.perm(10, 3))    # 720

# Exponentials:
print(special.exp10(2))       # 10**2 = 100
print(special.exp2(3))        # 2**3 = 8

# Accurate log(1+x), especially when x is very small:
print(special.log1p(1))       # ln(2)

# Real cube root:
print(special.cbrt(27))       # 3

# Error function (used in probability/statistics):
print(special.erf(1))

# Bessel function of the first kind, order n:
print(special.jv(0, 1))

# SPECIAL QUICK TABLE:
# special.gamma(x)      -> Gamma function / generalised factorial
# special.factorial(n)  -> n!
# special.comb(n,k)     -> combinations; order irrelevant
# special.perm(n,k)     -> permutations; order matters
# special.exp10(x)      -> 10**x
# special.exp2(x)       -> 2**x
# special.log1p(x)      -> accurate log(1+x)
# special.cbrt(x)       -> real cube root
# special.erf(x)        -> error function
# special.jv(n,x)       -> Bessel function of first kind


# ============================================================
# 11. SCIPY.NDIMAGE - IMAGE PROCESSING
# ============================================================

# ndimage treats images as NumPy arrays.
# Grayscale image -> 2-D (height, width).
# RGB image       -> 3-D (height, width, 3).
# RGB channels are Red, Green, Blue; 8-bit values usually range 0 to 255.

import numpy as np
from scipy import ndimage
from scipy import datasets

# Built-in grayscale sample image:
img = datasets.ascent()

# PPT mentions imageio.imread() or PIL.Image.open() to load real images.
# Example:
# import imageio.v3 as iio
# arr = iio.imread('image.png')
# OR:
# from PIL import Image
# arr = np.array(Image.open('image.png'))

# 1. Horizontal flip:
flip_lr = img[:, ::-1]
# RGB equivalent: arr[:, ::-1, :]
# Alternative: np.fliplr(img)

# 2. Vertical flip:
flip_ud = img[::-1, :]
# RGB equivalent: arr[::-1, :, :]
# Alternative: np.flipud(img)

# 3. Rotate by 45 degrees:
rotated = ndimage.rotate(img, angle=45)

# PPT RGB example with white outside fill:
# rotated = ndimage.rotate(arr, angle=45, reshape=True,
#                           mode='constant', cval=255)
# angle -> degrees; reshape=True expands canvas;
# mode='constant' fills outside area with cval; cval=255 means white.

# 4. Gaussian blur:
blurred = ndimage.gaussian_filter(img, sigma=3)
# Larger sigma generally produces stronger blur.
# RGB: apply separately to each channel, then stack:
# blurred_rgb = np.stack(
#     [ndimage.gaussian_filter(arr[:,:,c], sigma=4) for c in range(3)],
#     axis=-1
# )

# 5. Crop using NumPy slicing:
cropped = img[50:400, 50:400]
# RGB example from PPT: arr[40:180, 20:170] -> shape (140,150,3).

# 6. Median filter:
# Replaces pixel by median of its neighbourhood.
# Useful for salt-and-pepper noise; tends to preserve edges.
median_filtered = ndimage.median_filter(img, size=5)
# RGB: apply separately to channels and recombine with np.stack(..., axis=-1).

# 7. RGB to grayscale:
# Gray = 0.2989*R + 0.5870*G + 0.1140*B
# 'arr' must be an RGB image:
# gray = np.dot(arr[..., :3], [0.2989, 0.5870, 0.1140])
# gray = gray.astype(np.uint8)

# 8. Uniform / box filter:
# Replaces each pixel with mean of its neighbourhood.
uniform = ndimage.uniform_filter(img, size=5)
# PPT RGB example applies to each channel separately with size=9.

# 9. Sobel edge detection:
edges = ndimage.sobel(img)

# 10. Connected-component labelling:
# Labels connected non-zero regions in a binary image.
binary_image = img > 128
labels, count = ndimage.label(binary_image)
print("Connected components:", count)

# NDIMAGE QUICK TABLE:
# arr[:, ::-1, :]                 -> horizontal flip (RGB)
# arr[::-1, :, :]                 -> vertical flip (RGB)
# ndimage.rotate(arr, angle=45)   -> rotate
# ndimage.gaussian_filter(arr,sigma=3) -> Gaussian blur
# arr[y1:y2, x1:x2]               -> crop
# ndimage.median_filter(arr,size=5) -> median noise removal
# np.dot(arr, weights)            -> RGB to grayscale
# ndimage.uniform_filter(arr,size=5) -> mean smoothing
# ndimage.sobel(arr)              -> edge detection
# ndimage.label(binary_image)    -> connected-component labelling

# FILTER DIFFERENCES:
# Gaussian filter -> Gaussian-weighted blur / smoothing.
# Uniform filter  -> neighbourhood average / box smoothing.
# Median filter   -> neighbourhood median; good for salt-and-pepper noise.
# Sobel           -> detects edges.


# ============================================================
# 12. EXPERIMENT 11 - DISPLAYING IMAGE OPERATIONS
# ============================================================

import matplotlib.pyplot as plt
from scipy import ndimage, datasets
import numpy as np

img = datasets.ascent()
flipped = np.fliplr(img)
rotated = ndimage.rotate(img, angle=45)
blurred = ndimage.gaussian_filter(img, sigma=3)
cropped = img[50:400, 50:400]

fig, axes = plt.subplots(1, 4, figsize=(14, 4))
images = [flipped, rotated, blurred, cropped]
titles = ["Flipped", "Rotated", "Blurred", "Cropped"]

for ax, im, title in zip(axes, images, titles):
    ax.imshow(im, cmap='gray')
    ax.set_title(title)
    ax.axis('off')

plt.show()

# For grayscale images use cmap='gray'.
# RGB images can be displayed directly with imshow().


# ============================================================
# 13. EXPERIMENT 11 - DATASETS AND APPLICATIONS
# ============================================================

# Dataset URLs listed in Experiment 11:
#
# Titanic:
# https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv
# - Chi-square: sex vs survived
# - Chi-square: pclass vs survived
# - Pearson and Spearman correlation: age vs fare (drop missing values)
#
# Tips:
# https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv
# - One-sample t-test: total_bill vs $20
# - Levene then independent t-test: tip for smokers vs non-smokers
# - One-way ANOVA: total_bill across days
# - Paired t-test: synthetic before/after patient measurements
#
# Penguins:
# https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv
# - Shapiro-Wilk: flipper_length_mm for each species
# - Mann-Whitney U: flipper length between two species
# - Kruskal-Wallis: bill length across three species
# - Two-sample KS: body mass distribution between two islands
#
# Additional Experiment 11 practice:
# - Solve 3 equations in 3 unknowns with linalg.solve(), verify by substitution.
# - Normality check using Shapiro-Wilk and Q-Q plot with stats.probplot().
# - One-sample KS test for a uniform distribution.
# - Compare Wilcoxon and paired t-test on same before/after data.
# - Load scipy.datasets.face(), perform edge detection then uniform filtering.

# Q-Q plot pattern:
# import matplotlib.pyplot as plt
# from scipy import stats
# stats.probplot(data, dist='norm', plot=plt)
# plt.show()


# ============================================================
# 14. TEST-SELECTION MASTER TABLE
# ============================================================

# QUESTION / DATA STRUCTURE                  FUNCTION
#
# Test normality of one sample               stats.shapiro(x)
# Normality with tail sensitivity            stats.anderson(x,'norm')
# Normality using skew + kurtosis             stats.normaltest(x)
# Compare 2+ group variances                  stats.levene(a,b,...)
# Compare variances assuming normality        stats.bartlett(a,b,...)
# Linear numeric relationship                 stats.pearsonr(x,y)
# Monotonic rank relationship                  stats.spearmanr(x,y)
# Rank association / concordant pairs         stats.kendalltau(x,y)
# Association between categorical variables  stats.chi2_contingency(table)
# One sample mean vs fixed value              stats.ttest_1samp(x,popmean)
# Two independent group means                 stats.ttest_ind(a,b)
# Unequal variance independent means          stats.ttest_ind(a,b,equal_var=False)
# Same subjects before and after              stats.ttest_rel(before,after)
# 3+ independent group means                  stats.f_oneway(a,b,c,...)
# One sample vs theoretical distribution      stats.kstest(x,distribution,...)
# Compare two independent distributions       stats.ks_2samp(a,b)
# Two independent groups, non-parametric      stats.mannwhitneyu(a,b)
# Paired data, non-parametric                 stats.wilcoxon(a,b)
# 3+ independent groups, non-parametric       stats.kruskal(a,b,c,...)


# ============================================================
# 15. COMMON EXAM TRAPS
# ============================================================

# 1. Use linalg.solve(A,b), not inv(A) @ b, to solve Ax=b.
# 2. linalg.inv(A) requires square and non-singular A.
# 3. Cholesky requires a symmetric positive-definite matrix.
# 4. ddof=1 = sample variance/std; ddof=0 = population variance/std.
# 5. Modern stats.mode() returns a result object; with keepdims=True use
#    .mode[0] and .count[0].
# 6. SciPy kurtosis defaults to Fisher/excess kurtosis; normal = 0.
# 7. Anderson-Darling decision uses critical values, not a simple p-value.
# 8. Levene is more robust to non-normality than Bartlett.
# 9. Pearson = linear; Spearman/Kendall = rank-based.
# 10. Correlation does not prove causation.
# 11. Chi-square uses categorical frequency counts, not raw continuous values.
# 12. One-sample t = one sample vs fixed mean.
# 13. Independent t = two unrelated groups.
# 14. Paired t = same subjects / matched pairs measured twice.
# 15. ANOVA compares 3+ means; significant ANOVA does not say which groups differ.
# 16. Mann-Whitney = two independent groups; Wilcoxon = paired data.
# 17. Kruskal-Wallis = 3+ independent groups.
# 18. KS compares distributions; one-sample KS is not a direct test of a mean.
# 19. gamma(5)=4!=24; factorial(5)=5!=120.
# 20. Combination = selection/order irrelevant; permutation = arrangement/order matters.
# 21. Gaussian and uniform filters smooth; median removes impulse noise; Sobel detects edges.
# 22. Grayscale = 2-D; RGB = 3-D (height, width, 3).
# 23. For RGB filtering, PPT processes each channel and recombines with np.stack(..., axis=-1).
# 24. p < 0.05 -> reject H0; p >= 0.05 -> fail to reject H0.
#     Do not say p >= 0.05 proves H0.


# ============================================================
# 16. ONE-MINUTE FINAL REVISION
# ============================================================

# SCIPY = NumPy + scientific algorithms.
#
# linalg:
# det, inv, solve, eig, eigvals, svd, norm, lu, qr, cholesky
#
# stats descriptive:
# mean, median, mode, var, std, skew, kurtosis, describe,
# rankdata, percentile, zscore
#
# normality:
# shapiro, anderson, normaltest, kstest
#
# equal variance:
# levene, bartlett
#
# correlation:
# pearsonr, spearmanr, kendalltau
#
# categorical association:
# chi2_contingency
#
# parametric:
# ttest_1samp, ttest_ind, ttest_rel, f_oneway
#
# non-parametric:
# kstest, ks_2samp, mannwhitneyu, wilcoxon, kruskal
#
# special:
# gamma, factorial, comb, perm, exp10, exp2, log1p, cbrt, erf, jv
#
# ndimage:
# rotate, gaussian_filter, median_filter, uniform_filter, sobel, label
# plus NumPy slicing for flip/crop and np.dot weights for RGB -> grayscale.
