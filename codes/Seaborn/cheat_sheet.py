# ============================================================
# MODULE 4: MATPLOTLIB AND SEABORN
# COMPLETE REVISION + EXAM CHEAT SHEET
# Based on the 103-slide Module 4 PPT.
# One plain-text, code-style revision file.
# ============================================================

# ------------------------------------------------------------
# 0. INSTALLATION, IMPORTS AND DATA
# ------------------------------------------------------------

# Install:
# pip install matplotlib seaborn pandas numpy

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme()
sns.set_theme(style="whitegrid")

# User's downloaded CSV:
tips = pd.read_csv("tips.csv")

# Seaborn sample datasets used in the PPT:
# tips = sns.load_dataset("tips")
# flights = sns.load_dataset("flights")
# iris = sns.load_dataset("iris")
# These sample datasets may require internet access the first time.


# ------------------------------------------------------------
# 1. INTRODUCTION TO DATA VISUALIZATION
# ------------------------------------------------------------

# Data visualization = representing data graphically to identify:
# patterns, trends, comparisons, relationships, distributions,
# clusters and outliers.
#
# MATPLOTLIB:
# Foundational plotting library; gives detailed control.
# Useful for custom layouts and unusual/non-statistical charts.
#
# SEABORN:
# High-level statistical visualization library built on Matplotlib.
# Works especially well with Pandas DataFrames.
# Produces attractive statistical plots with less code.


# ------------------------------------------------------------
# 2. MATPLOTLIB ARCHITECTURE
# ------------------------------------------------------------

# Figure = complete canvas/window containing chart(s).
# Axes = individual plotting area inside a Figure.
# Axis = x-axis or y-axis; controls ticks, limits and labels.
# Artist = everything visible in a Figure (lines, text, labels, etc.).

# fig, ax = plt.subplots()
# fig = whole figure; ax = one plotting area.
# For multiple plots: fig, axes = plt.subplots(rows, columns)


# ------------------------------------------------------------
# 3. COMMON MATPLOTLIB TEMPLATE
# ------------------------------------------------------------

# Memorise this pattern. Most chart programs use it.

x = [1, 2, 3, 4]
y = [10, 20, 15, 30]

fig, ax = plt.subplots()
ax.plot(x, y)                 # Replace plot() with required chart function.
ax.set_title("Chart Title")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.grid(True)
plt.show()

# Styling parameters:
# color="red" or color="#028090"
# linestyle="-" / "--" / "-." / ":"
# linewidth=2
# marker="o" / "*" / "s" / "^"
# alpha=0.7                 transparency from 0 to 1
# label="Series name"       text used in legend
#
# Useful commands:
# ax.legend()                         show legend
# ax.grid(True)                       show grid
# ax.set_xlim(0, 10)                  x-axis limits
# ax.set_ylim(0, 100)                y-axis limits
# plt.xticks(rotation=45)             rotate tick labels
# plt.tight_layout()                  adjust spacing
# plt.savefig("chart.png", dpi=300, bbox_inches="tight")
# plt.show()


# ------------------------------------------------------------
# 4. MATPLOTLIB LINE PLOT
# ------------------------------------------------------------

# Purpose: shows trends or changes, often over time/ordered values.

x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 22, 30]

fig, ax = plt.subplots()
ax.plot(x, y, color="blue", linestyle="--",
        linewidth=2, marker="o", label="Sales")
ax.set_title("Line Plot")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.legend()
ax.grid(True)
plt.show()

# Multiple lines:
# ax.plot(x, y1, label="Class A")
# ax.plot(x, y2, label="Class B")
# ax.legend()


# ------------------------------------------------------------
# 5. MATPLOTLIB PIE CHART
# ------------------------------------------------------------

# Purpose: shows part-to-whole proportions/percentage share.
# Best with a small number of categories (roughly under 6-7).

labels = ["Python", "Java", "C++", "JavaScript", "Others"]
sizes = [40, 20, 15, 15, 10]
explode = [0.08, 0, 0, 0, 0]

fig, ax = plt.subplots()
ax.pie(sizes, labels=labels, autopct="%1.1f%%",
       explode=explode, startangle=90, shadow=True)
ax.set_title("Programming Language Share")
plt.show()

# labels = category names
# autopct = displays percentage on each slice
# explode = pulls selected slice outward
# startangle = rotates pie
# colors = slice colours
# shadow = adds shadow
# Bar chart is usually more accurate for comparing values.
# Avoid too many slices and 3-D pie charts.


# ------------------------------------------------------------
# 6. MATPLOTLIB VIOLIN PLOT
# ------------------------------------------------------------

# Purpose: shows distribution/density of numerical data.
# Wider part = more observations around that value.
# Can reveal skewness and multiple peaks.

np.random.seed(42)
data = [np.random.normal(0, std, 200) for std in range(1, 5)]

fig, ax = plt.subplots()
parts = ax.violinplot(data, showmeans=True, showmedians=True)

# Change violin body appearance:
for pc in parts["bodies"]:
    pc.set_facecolor("teal")
    pc.set_alpha(0.7)

ax.set_xticks([1, 2, 3, 4])
ax.set_xticklabels(["Grp1", "Grp2", "Grp3", "Grp4"])
ax.set_title("Violin Plot")
plt.show()

# showmeans=True       display mean
# showmedians=True     display median
# showextrema=True     display extrema
# IMPORTANT: Matplotlib violinplot() does not directly accept alpha.
# It returns a dictionary; set transparency through parts["bodies"].


# ------------------------------------------------------------
# 7. MATPLOTLIB SCATTER PLOT
# ------------------------------------------------------------

# Purpose: shows relationship between two numerical variables.
# Each dot represents one observation.

x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 7]

fig, ax = plt.subplots()
sc = ax.scatter(x, y, c=[10, 20, 30, 40, 50],
                cmap="viridis", s=100, alpha=0.7)
ax.set_title("Scatter Plot")
ax.set_xlabel("X")
ax.set_ylabel("Y")
plt.colorbar(sc, label="Value")
plt.show()

# c = colour or values used to colour points
# cmap = colour map
# s = marker size
# alpha = transparency
# marker = marker shape
# edgecolors = marker border colour
# colorbar = scale showing what colours represent


# ------------------------------------------------------------
# 8. MATPLOTLIB AREA PLOT
# ------------------------------------------------------------

# Purpose: fills the area under a line to show magnitude/trend.

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

fig, ax = plt.subplots()
ax.fill_between(x, y, color="teal", alpha=0.4)
ax.plot(x, y, color="teal")
ax.set_title("Area Plot")
ax.set_xlabel("Time")
ax.set_ylabel("Value")
plt.show()

# fill_between(x, y) fills between curve and baseline.
# alpha controls transparency.
# Stacked area: ax.stackplot(x, y1, y2, y3, labels=[...])
# Add ax.legend() when labels are supplied.


# ------------------------------------------------------------
# 9. MATPLOTLIB CONTOUR PLOT
# ------------------------------------------------------------

# Purpose: represents a 3-D function/surface in 2-D using
# contour lines. Each line joins points having the same Z value.

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2

fig, ax = plt.subplots()
contours = ax.contour(X, Y, Z, levels=15, cmap="viridis")
ax.clabel(contours)
ax.set_title("Contour Plot")
plt.show()

# Filled contour:
# filled = ax.contourf(X, Y, Z, levels=20, cmap="viridis")
# plt.colorbar(filled)
#
# contour()  = contour lines only
# contourf() = filled colour regions
# levels = number/locations of contour levels
# cmap = colour scheme
# colorbar = maps colours to numerical values


# ------------------------------------------------------------
# 10. MATPLOTLIB QUIVER PLOT
# ------------------------------------------------------------

# Purpose: displays a vector field using arrows.
# Arrow direction = vector direction; arrow length = magnitude.

x = np.linspace(-2, 2, 10)
y = np.linspace(-2, 2, 10)
X, Y = np.meshgrid(x, y)
U = -Y
V = X
magnitude = np.hypot(U, V)

fig, ax = plt.subplots()
q = ax.quiver(X, Y, U, V, magnitude, cmap="plasma")
plt.colorbar(q, label="Magnitude")
ax.set_title("Quiver Plot")
plt.show()

# X, Y = arrow positions
# U = horizontal vector component
# V = vertical vector component
# np.hypot(U, V) = sqrt(U**2 + V**2)


# ------------------------------------------------------------
# 11. MATPLOTLIB HISTOGRAM
# ------------------------------------------------------------

# Purpose: shows frequency distribution of continuous numerical data.
# Data is divided into intervals called bins.

np.random.seed(42)
data = np.random.normal(65, 12, 1000)

fig, ax = plt.subplots()
ax.hist(data, bins=25, color="teal",
        edgecolor="white", alpha=0.85)
ax.axvline(data.mean(), color="red", linestyle="--",
           linewidth=2, label=f"Mean = {data.mean():.1f}")
ax.set_title("Marks Distribution")
ax.set_xlabel("Marks")
ax.set_ylabel("Frequency")
ax.legend()
plt.show()

# bins = number of intervals
# edgecolor = border colour
# alpha = transparency
# ax.axvline(value) = vertical reference line
# ax.axhline(value) = horizontal reference line
#
# HISTOGRAM vs BAR CHART:
# Histogram = continuous numerical values grouped into bins.
# Bar chart = separate/discrete categories.
# Histogram bars normally touch; bar chart bars normally have gaps.


# ------------------------------------------------------------
# 12. MATPLOTLIB BAR CHART
# ------------------------------------------------------------

# Purpose: compares values across discrete categories.

branches = ["CSE", "ECE", "MECH", "CIVIL", "IT"]
students = [320, 280, 210, 150, 260]

fig, ax = plt.subplots()
bars = ax.bar(branches, students, color="teal")
ax.bar_label(bars, padding=3)
ax.set_title("Students per Branch")
ax.set_xlabel("Branch")
ax.set_ylabel("Number of Students")
plt.show()

# ax.bar() = vertical bars
# ax.barh() = horizontal bars
# ax.bar_label() = writes values on bars

# Grouped bar chart pattern:
# x = np.arange(len(categories))
# width = 0.35
# ax.bar(x - width/2, values1, width, label="Group A")
# ax.bar(x + width/2, values2, width, label="Group B")
# ax.set_xticks(x)
# ax.set_xticklabels(categories)
# ax.legend()

# Stacked bar chart pattern:
# ax.bar(categories, values1, label="A")
# ax.bar(categories, values2, bottom=values1, label="B")
# ax.legend()


# ------------------------------------------------------------
# 13. MESHGRID
# ------------------------------------------------------------

# Purpose: creates coordinate matrices from two 1-D arrays.
# Used with contour, quiver and surface plots.

x = np.array([1, 2, 3])
y = np.array([10, 20])
X, Y = np.meshgrid(x, y)

# X repeats x-values across rows:
# [[1, 2, 3],
#  [1, 2, 3]]
#
# Y repeats y-values down columns:
# [[10, 10, 10],
#  [20, 20, 20]]
#
# X and Y have matching 2-D shapes.
# X.T and Y.T transpose (swap rows and columns).


# ------------------------------------------------------------
# 14. SUBPLOTS - MULTIPLE CHARTS IN ONE FIGURE
# ------------------------------------------------------------

# Purpose: creates a grid of independent Axes in one Figure.

x = np.linspace(0, 10, 100)
fig, axes = plt.subplots(2, 2)

axes[0, 0].plot(x, np.sin(x))
axes[0, 0].set_title("Sine")

axes[0, 1].plot(x, np.cos(x))
axes[0, 1].set_title("Cosine")

axes[1, 0].bar(["A", "B", "C"], [3, 7, 5])
axes[1, 0].set_title("Bar")

axes[1, 1].scatter(np.random.rand(30), np.random.rand(30))
axes[1, 1].set_title("Scatter")

fig.suptitle("Multiple Charts")
plt.tight_layout()
plt.show()

# plt.subplots(rows, columns)
# axes[row, column] accesses one subplot.
# axes[0,0] = first row, first column.
# axes[0,1] = first row, second column.
# axes[1,0] = second row, first column.
# axes[1,1] = second row, second column.
# fig.suptitle() = overall figure title.
# ax.set_title() = title of one subplot.
# plt.tight_layout() = adjusts spacing to avoid overlap.


# ------------------------------------------------------------
# 15. OTHER USEFUL MATPLOTLIB COMMANDS
# ------------------------------------------------------------

# Heat map using Matplotlib:
# plt.imshow(matrix, cmap="viridis")
# plt.colorbar()
# plt.show()

# Annotation:
# ax.annotate("Peak", xy=(x_value, y_value))

# Save high-resolution chart:
# plt.savefig("chart.png", dpi=300, bbox_inches="tight")

# Rotate x tick labels:
# plt.xticks(rotation=45)

# Reference lines:
# ax.axhline(y=50, color="red", linestyle="--")
# ax.axvline(x=10, color="blue", linestyle="--")


# ============================================================
# PART B: SEABORN
# ============================================================


# ------------------------------------------------------------
# 16. SEABORN BASICS AND COMMON PATTERN
# ------------------------------------------------------------

# Seaborn is built on Matplotlib and designed for statistical plots.
# It integrates closely with Pandas DataFrames.

# Typical Seaborn pattern:
# sns.set_theme(style="whitegrid")
# sns.CHART_FUNCTION(data=df, x="column", y="column")
# plt.title("Title")
# plt.show()

# data=df = DataFrame being used.
# x="column" = DataFrame column mapped to x-axis.
# y="column" = DataFrame column mapped to y-axis.
# hue="column" = colour groups by category.
# style="column" = marker/line style by category.
# size="column" = marker size/line width by variable.
# row="column", col="column" = separate grid panels.


# ------------------------------------------------------------
# 17. AXES-LEVEL vs FIGURE-LEVEL FUNCTIONS
# ------------------------------------------------------------

# Axes-level:
# Draws one plot on an Axes.
# Examples: boxplot, violinplot, scatterplot, histplot, barplot.
#
# Figure-level:
# Manages its own figure and can create grids.
# Examples: catplot, relplot, pairplot, jointplot.
#
# PairGrid and FacetGrid are grid objects for custom plot mapping.


# ============================================================
# SEABORN CATEGORICAL PLOTS
# ============================================================


# ------------------------------------------------------------
# 18. BOX PLOT
# ------------------------------------------------------------

# Purpose: summarises numerical distribution across categories.
#
# Q1 = 25th percentile
# Median = 50th percentile
# Q3 = 75th percentile
# IQR = Q3 - Q1
# Box = Q1 to Q3.
# Middle line = median.
# Whiskers = range extending from the box under box-plot rule.
# Points beyond whiskers = potential outliers.

sns.boxplot(data=tips, x="day", y="total_bill", hue="sex")
plt.title("Total Bill by Day and Gender")
plt.show()

# hue splits each category into groups using colours.


# ------------------------------------------------------------
# 19. VIOLIN PLOT (SEABORN)
# ------------------------------------------------------------

# Purpose: shows distribution shape/density by category.
# Wider area = more observations at that value.
# Can reveal multiple peaks.

sns.violinplot(data=tips, x="day", y="total_bill",
               hue="sex", split=True)
plt.title("Violin Plot: Total Bill Distribution")
plt.show()

# split=True = two hue levels shown on opposite halves.
# inner options: "box", "quart", "stick", None.
#
# Box plot = quartiles, median, whiskers and potential outliers.
# Violin plot = density shape, optionally with internal summary.


# ------------------------------------------------------------
# 20. POINT PLOT
# ------------------------------------------------------------

# Purpose: plots aggregate (mean by default) per category as points
# connected by a line. Error bars show uncertainty
# (95% confidence interval by default).

sns.pointplot(data=tips, x="day", y="total_bill", hue="sex")
plt.title("Mean Total Bill by Day")
plt.show()

# Useful for comparing trends/interactions across categories.
# Point plot x-axis is categorical.
# Line plot is generally for continuous/time-ordered x-axis.


# ------------------------------------------------------------
# 21. LINE PLOT (SEABORN)
# ------------------------------------------------------------

# Purpose: trends over continuous or time-ordered values.
# Seaborn can aggregate multiple y-values for each x-value.

# PPT flights dataset:
# flights = sns.load_dataset("flights")
# sns.lineplot(data=flights, x="year", y="passengers", marker="o")
# plt.title("Airline Passengers over Years")
# plt.show()

# Local CSV alternative:
# flights = pd.read_csv("flights.csv")
# sns.lineplot(data=flights, x="year", y="passengers", marker="o")
# plt.show()

# marker="o" highlights data points.
# hue= separates lines by category.
# style= changes line style.
# size= changes line width.
# Multiple y-values per x may be aggregated with a confidence band.


# ------------------------------------------------------------
# 22. COUNT PLOT
# ------------------------------------------------------------

# Purpose: counts observations in each category.
# Does not require a numerical y-column.

sns.countplot(data=tips, x="day", hue="sex")
plt.title("Number of Visits by Day and Gender")
plt.show()

# Similar Pandas operation:
# tips["day"].value_counts()
#
# countplot = counts rows.
# barplot = aggregates a numerical y-column.


# ------------------------------------------------------------
# 23. BAR PLOT (SEABORN)
# ------------------------------------------------------------

# Purpose: aggregate numerical values by category.
# Mean is the default estimator.
# Error bars show uncertainty/confidence interval.

sns.barplot(data=tips, x="day", y="total_bill", hue="sex")
plt.title("Average Total Bill by Day")
plt.show()

# Change estimator:
# sns.barplot(data=tips, x="day", y="total_bill",
#             estimator=np.median)
#
# IMPORTANT:
# barplot = numerical aggregate (mean by default).
# countplot = frequency/count of records.


# ------------------------------------------------------------
# 24. STRIP PLOT
# ------------------------------------------------------------

# Purpose: shows every individual observation as a dot.
# Jitter spreads overlapping points slightly.

sns.stripplot(data=tips, x="day", y="total_bill",
              hue="sex", dodge=True)
plt.title("Individual Bill Values")
plt.show()

# dodge=True separates hue groups side-by-side.
# Large datasets can look cluttered due to overlapping points.


# ------------------------------------------------------------
# 25. SWARM PLOT
# ------------------------------------------------------------

# Purpose: similar to strip plot, but positions points to avoid
# overlap. Creates a beeswarm shape.
# Width at a value reflects local density.

sns.swarmplot(data=tips, x="day", y="total_bill",
              hue="sex", size=3)
plt.title("Non-overlapping Bill Values")
plt.show()

# stripplot = jitter helps spread points.
# swarmplot = algorithmically avoids overlap.
# Swarm plot is slower for large datasets.


# ------------------------------------------------------------
# 26. FACTOR PLOT / CATPLOT
# ------------------------------------------------------------

# Modern Seaborn categorical figure-level function: catplot().
# kind= selects the plot type.
# col= and row= create separate panels (facets).

g = sns.catplot(data=tips, x="day", y="total_bill",
                hue="sex", col="time", kind="bar",
                height=4, aspect=0.9)
g.fig.suptitle("Bill by Day and Time", y=1.05)
plt.show()

# Common kind values:
# "bar", "box", "violin", "point", "strip", "swarm"
# col="time" = one panel per time category.
# row="sex" = one row per gender category.
# catplot() returns a FacetGrid.


# ------------------------------------------------------------
# 27. FACET GRID
# ------------------------------------------------------------

# Purpose: creates a grid of plots for subsets of a dataset.
# row= and col= divide data into panels.
# map() applies a plotting function to every panel.

g = sns.FacetGrid(tips, row="sex", col="time",
                  hue="smoker", height=3)
g.map(sns.scatterplot, "total_bill", "tip")
g.add_legend()
g.fig.suptitle("Bill vs Tip by Time and Gender", y=1.03)
plt.show()

# row="sex" = separate rows by gender.
# col="time" = separate columns by lunch/dinner.
# hue="smoker" = colour by smoker category.
# map() = applies plotting function to each panel.
# add_legend() = displays legend.
# FacetGrid is general/customizable; catplot is convenient
# for categorical plot types.


# ============================================================
# SEABORN CONTINUOUS PLOTS
# ============================================================


# ------------------------------------------------------------
# 28. SCATTER PLOT (SEABORN)
# ------------------------------------------------------------

# Purpose: relationship between two numerical variables.

sns.scatterplot(data=tips, x="total_bill", y="tip",
                hue="time", size="size", style="sex")
plt.title("Total Bill vs Tip")
plt.show()

# hue = colour by category.
# size = marker size by variable.
# style = marker shape by category.
# Each dot = one observation.


# ------------------------------------------------------------
# 29. REGRESSION PLOT
# ------------------------------------------------------------

# Purpose: scatter points plus fitted regression line.
# Helps identify a linear trend/relationship.

sns.regplot(data=tips, x="total_bill", y="tip",
            scatter_kws={"alpha": 0.6})
plt.title("Regression: Total Bill vs Tip")
plt.show()

# Shaded band = confidence interval around estimated line.
# order= can fit polynomial trend, e.g. order=2.
# Positive slope = positive association.
# Regression does not by itself prove causation.


# ------------------------------------------------------------
# 30. UNIVARIATE DISTRIBUTION PLOT
# ------------------------------------------------------------

# Purpose: shows distribution of one numerical variable.

sns.histplot(data=tips, x="total_bill", kde=True)
plt.title("Distribution of Total Bill")
plt.show()

# histplot() = histogram.
# kde=True = adds smooth Kernel Density Estimate curve.
# KDE alone:
# sns.kdeplot(data=tips, x="total_bill")
# plt.show()
#
# Univariate = one variable.
# Bivariate = two variables.


# ------------------------------------------------------------
# 31. JOINT PLOT
# ------------------------------------------------------------

# Purpose: central bivariate plot plus marginal distributions
# of x and y (usually histograms).

g = sns.jointplot(data=tips, x="total_bill", y="tip",
                  kind="scatter", height=6)
g.fig.suptitle("Joint Plot: Bill vs Tip", y=1.02)
plt.show()

# kind options:
# "scatter" = scatter
# "reg" = regression
# "kde" = density
# "hex" = hexagonal bins
#
# Returns a JointGrid.
# Compactly combines two distributions and their relationship.


# ------------------------------------------------------------
# 32. JOINT HEXBIN PLOT
# ------------------------------------------------------------

# Purpose: hexagonal bins in the central bivariate plot.
# Colour intensity represents number of observations in each hexagon.
# Useful when many scatter points overlap.

g = sns.jointplot(data=tips, x="total_bill", y="tip",
                  kind="hex", height=6)
g.fig.suptitle("Joint Hexbin: Bill vs Tip", y=1.02)
plt.show()

# Marginal distributions remain on top and right.
# Colour intensity indicates relative count (according to cmap).


# ------------------------------------------------------------
# 33. PAIR PLOT
# ------------------------------------------------------------

# Purpose: automatically plots pairwise relationships between
# numerical columns in a DataFrame.
#
# Off-diagonal = scatter plots between pairs of variables.
# Diagonal = distribution of each individual variable.
# hue= colours observations by a categorical variable.

# PPT Iris example:
# iris = sns.load_dataset("iris")
# g = sns.pairplot(iris, hue="species", height=1.8)
# g.fig.suptitle("Pair Plot: Iris Feature Relationships", y=1.02)
# plt.show()

# Example using the already downloaded tips.csv:
g = sns.pairplot(tips, vars=["total_bill", "tip", "size"],
                 hue="sex", height=2)
plt.show()

# Gives an overview of many pairwise relationships.
# Too many columns make it crowded and slow.


# ------------------------------------------------------------
# 34. PAIR GRID
# ------------------------------------------------------------

# Purpose: customizable, lower-level version of pairplot().
# PairGrid creates the grid; you choose the plots.

# PPT Iris example:
# iris = sns.load_dataset("iris")
# g = sns.PairGrid(iris, hue="species", height=1.8)
# g.map_diag(sns.histplot)
# g.map_offdiag(sns.scatterplot)
# g.add_legend()
# g.fig.suptitle("PairGrid: Custom Diagonal & Off-diagonal Plots",
#                y=1.02)
# plt.show()

# map_diag() = plots on diagonal.
# map_offdiag() = plots outside diagonal.
# map_upper() = plots in upper triangle.
# map_lower() = plots in lower triangle.
# add_legend() = adds legend.
#
# Pair Plot = automatic.
# Pair Grid = customise which plots appear in each region.


# ------------------------------------------------------------
# 35. HEAT MAP
# ------------------------------------------------------------

# Purpose: displays a 2-D matrix as coloured cells.
# Useful for correlation matrices, pivot tables and patterns.
# annot=True writes numbers inside cells.
# cmap selects colour scale.

# Correlation heat map using tips:
corr = tips.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heat Map")
plt.show()

# PPT flights example:
# flights = sns.load_dataset("flights")
# pivot = flights.pivot(index="month",
#                       columns="year",
#                       values="passengers")
# sns.heatmap(pivot, cmap="viridis",
#             cbar_kws={"label": "Passengers"})
# plt.title("Passengers by Month and Year")
# plt.show()

# pivot() is a Pandas function, not a Seaborn function.
# index = matrix rows.
# columns = matrix columns.
# values = values placed inside cells.
#
# Common parameters:
# annot=True
# cmap="viridis"
# cmap="coolwarm"
# cbar=True
# cbar_kws={"label": "value"}
#
# Correlation:
# +1 = perfect positive linear correlation.
# -1 = perfect negative linear correlation.
#  0 = no linear correlation.


# ------------------------------------------------------------
# 36. IMPORTANT SEABORN PARAMETERS
# ------------------------------------------------------------

# data=df       DataFrame to plot.
# x="column"    variable mapped to x-axis.
# y="column"    variable mapped to y-axis.
# hue="column"  colour groups.
# style="col"   marker/line style groups.
# size="col"    marker size or line width groups.
# col="column"  separate grid columns/facets.
# row="column"  separate grid rows/facets.
# kind="bar"    plot type in functions such as catplot/jointplot.
# split=True    split violin by hue groups.
# dodge=True    separate hue groups side-by-side.
# kde=True      add density curve to histogram.
# annot=True    print values inside heatmap cells.


# ------------------------------------------------------------
# 37. MATPLOTLIB vs SEABORN
# ------------------------------------------------------------

# MATPLOTLIB:
# - Foundational, lower-level plotting engine.
# - Full control over Figure, Axes, layout and styling.
# - Useful for custom annotations and unusual layouts.
# - Useful for contour, quiver and meshgrid-based plots.
#
# SEABORN:
# - High-level statistical visualization.
# - Integrates directly with Pandas DataFrames.
# - Less code for statistical plots.
# - Useful for distributions, category comparisons,
#   relationships and correlation heat maps.
#
# IMPORTANT: Seaborn is built on Matplotlib.
# They can be mixed:
# sns.barplot(data=tips, x="day", y="total_bill")
# plt.xticks(rotation=45)
# plt.axhline(20, color="red", linestyle="--")
# plt.show()


# ------------------------------------------------------------
# 38. CHART SELECTION - WHICH CHART SHOULD I USE?
# ------------------------------------------------------------

# Compare categories                  -> Bar chart
# Count category frequency            -> Count plot
# Numerical distribution               -> Histogram / KDE
# Compare distributions by category   -> Box / Violin
# Show every individual observation   -> Strip / Swarm
# Relationship between two numbers    -> Scatter
# Relationship with fitted trend      -> Regression plot
# Trend over time                     -> Line plot
# Two variables + marginal spread     -> Joint plot
# Pairwise relationships (many vars)  -> Pair plot / PairGrid
# Numerical matrix / correlation      -> Heat map
# Vector direction and magnitude      -> Quiver
# Contour levels of a 2-D function    -> Contour / Contourf
# Part-to-whole percentages           -> Pie chart
# Filled area under a line            -> Area plot


# ------------------------------------------------------------
# 39. IMPORTANT DIFFERENCES FOR EXAMS
# ------------------------------------------------------------

# FIGURE vs AXES:
# Figure = complete canvas; Axes = individual plotting area.

# CONTOUR vs CONTOURF:
# contour() = lines only; contourf() = filled regions.

# BAR CHART vs HISTOGRAM:
# Bar chart = categories; histogram = numerical bins.

# BARPLOT vs COUNTPLOT:
# barplot = aggregate of numerical y-values (mean by default).
# countplot = frequency/number of records in each category.

# STRIP PLOT vs SWARM PLOT:
# stripplot = jitter spreads points.
# swarmplot = algorithmically avoids point overlap.

# BOX PLOT vs VIOLIN PLOT:
# boxplot = quartiles, median, whiskers and potential outliers.
# violinplot = density shape; can show multiple peaks.

# PAIRPLOT vs PAIRGRID:
# pairplot = automatic pairwise grid.
# PairGrid = customisable pairwise grid.

# JOINTPLOT vs PAIRPLOT:
# jointplot = two variables plus marginal distributions.
# pairplot = pairwise relationships among several variables.

# MATPLOTLIB vs SEABORN:
# Matplotlib = detailed manual control.
# Seaborn = high-level statistical plots.


# ------------------------------------------------------------
# 40. COMMON EXAM / PROGRAMMING MISTAKES
# ------------------------------------------------------------

# 1. Forgetting plt.show().
# 2. Forgetting import matplotlib.pyplot as plt.
# 3. Forgetting import seaborn as sns.
# 4. Using incorrect DataFrame column names.
# 5. Forgetting data=df when passing DataFrame column names.
# 6. Using numerical y with countplot; countplot counts categories.
# 7. Confusing barplot (aggregate) and countplot (frequency).
# 8. Confusing histogram bins with category bars.
# 9. Forgetting plt.subplots(2,2) returns a 2-D axes array.
# 10. For a Seaborn grid, use g.fig.suptitle() for overall title.
# 11. pivot() belongs to Pandas.
# 12. hue divides groups by colour.
# 13. Too many columns make pairplot crowded.
# 14. swarmplot can be slow for large datasets.
# 15. Correlation/regression does not prove causation.
# 16. Matplotlib violinplot alpha is set through parts["bodies"].
# 17. For median barplot estimator, use estimator=np.median.


# ------------------------------------------------------------
# 41. MATPLOTLIB FUNCTION QUICK LOOKUP
# ------------------------------------------------------------

# Line plot             ax.plot(x, y)
# Pie chart             ax.pie(values, labels=labels)
# Violin plot           ax.violinplot(data)
# Scatter plot          ax.scatter(x, y)
# Area plot             ax.fill_between(x, y)
# Stacked area          ax.stackplot(x, y1, y2)
# Contour lines         ax.contour(X, Y, Z)
# Filled contour        ax.contourf(X, Y, Z)
# Vector field          ax.quiver(X, Y, U, V)
# Histogram             ax.hist(data, bins=20)
# Vertical bar          ax.bar(categories, values)
# Horizontal bar        ax.barh(categories, values)
# Multiple charts       plt.subplots(rows, columns)
# Heat map              plt.imshow(matrix)
# Save chart            plt.savefig("chart.png", dpi=300)


# ------------------------------------------------------------
# 42. SEABORN FUNCTION QUICK LOOKUP
# ------------------------------------------------------------

# Box plot              sns.boxplot()
# Violin plot           sns.violinplot()
# Point plot            sns.pointplot()
# Line plot             sns.lineplot()
# Count plot            sns.countplot()
# Bar plot              sns.barplot()
# Strip plot            sns.stripplot()
# Swarm plot            sns.swarmplot()
# Factor/categorical    sns.catplot()
# Facet grid            sns.FacetGrid()
# Scatter plot          sns.scatterplot()
# Regression plot       sns.regplot()
# Histogram + KDE       sns.histplot(kde=True)
# KDE only              sns.kdeplot()
# Joint plot            sns.jointplot()
# Pair plot             sns.pairplot()
# Pair grid             sns.PairGrid()
# Heat map              sns.heatmap()


# ------------------------------------------------------------
# 43. PRACTICAL / EXPERIMENT CHECKLIST
# ------------------------------------------------------------

# [ ] Correct imports.
# [ ] Data created or loaded correctly.
# [ ] CSV filename/path is correct.
# [ ] DataFrame column names match exactly.
# [ ] Correct chart function selected.
# [ ] X and Y data have compatible lengths.
# [ ] Title provided.
# [ ] X-axis and Y-axis labels provided where appropriate.
# [ ] Legend included when multiple series/groups are shown.
# [ ] plt.show() called.
# [ ] Chart is readable and not overcrowded.
# [ ] Save with dpi=300 if high-resolution output is required.


# ------------------------------------------------------------
# 44. LAST-MINUTE MEMORY MAP
# ------------------------------------------------------------

# MATPLOTLIB:
# create figure/axes -> draw chart -> title/labels -> legend/grid
# -> show or save.
#
# MATPLOTLIB TEMPLATE:
# fig, ax = plt.subplots()
# ax.CHART_FUNCTION(...)
# ax.set_title(...)
# ax.set_xlabel(...)
# ax.set_ylabel(...)
# plt.show()
#
# SEABORN:
# import sns -> set theme -> load/read DataFrame
# -> sns.CHART_FUNCTION(data=df, x="...", y="...")
# -> title -> show.
#
# Remember the purpose of the graph first.
# Then remember its function name and special parameters.
# Most programs reuse the same basic structure.
#
# ============================================================
# END OF MODULE 4 COMPLETE REVISION / CHEAT SHEET
# ============================================================
