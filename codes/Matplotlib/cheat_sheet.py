# pyright: reportUndefinedVariable=false
# cSpell:disable

# MATPLOTLIB — COMPLETE EXAM CHEAT SHEET

# Based on Module 4 PPT and Experiment 9 manual.

# 1. Introduction and installation

# Matplotlib is Python’s foundational 2-D plotting library. It converts
# data into visual charts to reveal trends, patterns, comparisons,
# distributions and outliers.

# pip install matplotlib
import matplotlib.pyplot as plt
import numpy as np

# Two interfaces: - Pyplot: plt.plot(), plt.title(), plt.show() -
# Object-oriented: fig, ax = plt.subplots() then ax.plot(); recommended
# for customization and multiple plots.

# 2. Figure anatomy — important theory

# -   Figure: entire canvas/window; can contain multiple plots.
# -   Axes: one individual plotting area with its own x-axis, y-axis,
# title and data.
# -   Axis: the x-axis or y-axis object; controls ticks, tick labels and
# limits.
# -   Artist: every visible item, such as lines, text, labels, patches and
# images.

# Remember: Figure = whole canvas; Axes = graph area; Axis = x/y scale;
# Artist = visible element.

# 3. Standard pattern — memorise this

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 25, 18, 30, 22]

# fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title("Graph Title")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.legend()
ax.grid(alpha=0.3)
plt.show()

# Most graphs follow: import → prepare data → create figure/axes → call
# graph function → add title/labels/legend/grid → show or save.

# Pyplot and object-oriented equivalents: - plt.title() ↔ ax.set_title() -
# plt.xlabel() ↔ ax.set_xlabel() - plt.ylabel() ↔ ax.set_ylabel() -
# plt.legend() ↔ ax.legend() - plt.grid() ↔ ax.grid()

# 4. Common customization

# -   color: colour of line/bar/marker.
# -   linestyle: '-', '--', '-.', ':'.
# -   linewidth: line thickness.
# -   marker: 'o', 's', '^', '*', 'x', '+'.
# -   markersize: marker size.
# -   label: series name displayed in legend.
# -   alpha: transparency; 0 = transparent, 1 = opaque.
# -   cmap: colour map, e.g. 'viridis'.
# -   edgecolor: border colour.
# -   figsize=(8,5): figure width and height in inches.

# Useful methods:

ax.set_xlim(0, 10)
ax.set_ylim(0, 100)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(["A", "B", "C"])
ax.grid(True, alpha=0.3)
ax.legend()
fig.suptitle("Overall Figure Title")
plt.tight_layout()
plt.savefig("chart.png", dpi=300, bbox_inches="tight")
plt.show()

# Give each series a label and call legend() when multiple series are
# plotted.

# 5. Line plot — ax.plot()

# Purpose: shows trends or changes over an ordered/continuous variable,
# especially time. Points are connected.

x = [1, 2, 3, 4, 5]
sales = [10, 25, 18, 30, 22]

# fig, ax = plt.subplots()
ax.plot(x, sales, color="blue", marker="o",
        linestyle="--", linewidth=2, label="Sales")
ax.set_title("Weekly Sales Trend")
ax.set_xlabel("Day")
ax.set_ylabel("Sales")
ax.legend()
ax.grid(alpha=0.3)
plt.show()

# Multiple lines: call ax.plot() multiple times on the same Axes with
# different labels/styles. Use ax.axhline(y=40, ...) for a horizontal
# threshold and ax.axvline(x=5, ...) for a vertical reference line.

# 6. Pie chart — ax.pie()

# Purpose: shows parts of a whole as proportional slices. Best with a
# small number of categories (typically fewer than 6–7).

labels = ["Python", "Java", "C++", "Other"]
values = [40, 25, 20, 15]
explode = [0.08, 0, 0, 0]

# fig, ax = plt.subplots()
ax.pie(values, labels=labels, autopct="%1.1f%%",
       explode=explode, startangle=90, shadow=True)
ax.set_title("Programming Language Share")
plt.show()

# Parameters: - labels: category names. - autopct="%1.1f%%": displays
# percentage on each slice. - explode: moves selected slice outward. -
# colors: slice colours. - startangle: rotates chart. - shadow: adds
# shadow. Use a bar chart for precise comparisons; too many pie slices
# become difficult to read.

# 7. Violin plot — ax.violinplot()

# Purpose: shows the distribution shape of numerical data. Combines a
# box-plot-like summary with a mirrored kernel-density shape. Wider parts
# indicate greater data density. Can reveal skewness and multiple peaks.

# np.random.seed(42)
group_a = np.random.normal(70, 10, 100)
group_b = np.random.normal(60, 15, 100)

# fig, ax = plt.subplots()
ax.violinplot([group_a, group_b],
              showmeans=True, showmedians=True)
ax.set_xticks([1, 2])
ax.set_xticklabels(["Section A", "Section B"])
ax.set_title("Marks Distribution by Section")
ax.set_ylabel("Marks")
plt.show()

# -   showmeans=True: shows mean.
# -   showmedians=True: shows median.
# -   violinplot() returns a dictionary. To style bodies:

parts = ax.violinplot(data, showmeans=True)
for body in parts["bodies"]:
    body.set_facecolor("teal")
    body.set_alpha(0.7)

# Important: Matplotlib’s violinplot() does not accept alpha directly in
# the usual way; style the returned bodies. Violin reveals density/shape;
# box plot summarizes quartiles, median, whiskers and potential outliers.

# 8. Scatter plot — ax.scatter()

# Purpose: plots individual x-y points without connecting lines. Used to
# inspect relationships/correlation between numerical variables.

hours = [1, 2, 3, 4, 5, 6, 7]
marks = [35, 45, 50, 65, 70, 85, 90]

# fig, ax = plt.subplots()
sc = ax.scatter(hours, marks, color="crimson", alpha=0.7)
ax.set_title("Study Hours vs Marks")
ax.set_xlabel("Hours Studied")
ax.set_ylabel("Marks")
plt.show()

# Parameters: - c: colour or numeric values mapped to colours. - s: marker
# size; an array creates different-sized bubbles. - cmap: colour map for
# numeric colour values. - alpha: transparency. - edgecolors: marker
# border. Bubble/colour mapping:

sc = ax.scatter(x, y, c=colour_values, s=sizes,
                cmap="viridis", alpha=0.7, edgecolors="black")
plt.colorbar(sc, ax=ax, label="Value")

# Colorbar explains the colour scale. Scatter can show x, y, a third
# variable through colour and a fourth through size.

# 9. Area plot — ax.fill_between()

# Purpose: shades the region between a curve and a baseline; emphasizes
# magnitude/volume and change over time.

days = np.arange(1, 8)
rainfall = [2, 5, 3, 8, 6, 1, 4]

# fig, ax = plt.subplots()
ax.fill_between(days, rainfall, color="skyblue",
                alpha=0.6, label="Rainfall")
ax.plot(days, rainfall, color="steelblue")
ax.set_title("Weekly Rainfall")
ax.set_xlabel("Day")
ax.set_ylabel("Rainfall")
ax.legend()
plt.show()

# -   fill_between(x, y1, y2): shades between two curves.
# -   fill_between(x, y, where=(y > threshold)): shades only where
# condition is true.
# -   stackplot(x, y1, y2, y3): creates a stacked area plot. alpha helps
# compare overlapping filled areas.

# 10. Meshgrid — np.meshgrid()

# Purpose: converts two 1-D coordinate arrays into 2-D coordinate matrices
# containing every x-y combination. Used before calculating a 2-D function
# for contour or quiver plots.

x = np.linspace(-3, 3, 5)
y = np.linspace(-3, 3, 4)
X, Y = np.meshgrid(x, y)

# X repeats x-values across rows; Y repeats y-values down columns.
# Remember: 1-D x and y → meshgrid → 2-D X and Y → calculate Z or U/V.

# 11. Contour plot — ax.contour() / ax.contourf()

# Purpose: visualizes a 3-D surface Z=f(X,Y) in 2-D using lines or filled
# regions, like a topographic map. Requires meshgrid.

x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X**2 + Y**2) * np.exp(-0.1*(X**2 + Y**2))

# fig, ax = plt.subplots()
cs = ax.contourf(X, Y, Z, levels=20, cmap="viridis")
ax.contour(X, Y, Z, levels=20, colors="white", linewidths=0.3)
plt.colorbar(cs, ax=ax, label="Z value")
ax.set_title("Filled Contour Plot")
ax.set_xlabel("X")
ax.set_ylabel("Y")
plt.show()

# -   contour(): contour lines only.
# -   contourf(): filled contour regions.
# -   levels: number/positions of contour levels.
# -   cmap: colour map.
# -   colorbar: maps colours to Z values.

# 12. Quiver plot — ax.quiver()

# Purpose: displays a 2-D vector field using arrows. Each arrow shows
# direction and magnitude. Used for fluid flow, wind, electric/magnetic
# fields and gradients.

x = np.linspace(-2, 2, 12)
y = np.linspace(-2, 2, 12)
X, Y = np.meshgrid(x, y)
U = -Y
V = X
magnitude = np.hypot(U, V)

# fig, ax = plt.subplots()
q = ax.quiver(X, Y, U, V, magnitude, cmap="plasma")
plt.colorbar(q, ax=ax, label="Magnitude")
ax.set_title("Quiver Plot: Vector Field")
ax.set_xlabel("X")
ax.set_ylabel("Y")
plt.show()

# -   X,Y = arrow positions.
# -   U = horizontal/x component.
# -   V = vertical/y component.
# -   Optional fifth array colours arrows by magnitude.
# -   np.hypot(U,V) calculates vector magnitude. Experiment 9 gradient
# example: for Z = X**2 - Y**2, gradient components are U = 2*X,
# V = -2*Y. Quiver shows direction of steepest increase; contour shows
# equal-Z levels.

# 13. Histogram — ax.hist()

# Purpose: shows frequency distribution of continuous numerical data by
# dividing values into intervals called bins. Reveals normal, skewed or
# bimodal distributions.

scores = np.random.randint(40, 100, 200)
fig, ax = plt.subplots()
ax.hist(scores, bins=10, color="orange",
        edgecolor="black", alpha=0.85)
ax.set_title("Distribution of Scores")
ax.set_xlabel("Score")
ax.set_ylabel("Frequency")
plt.show()

# -   bins: number of intervals.
# -   edgecolor: bar border.
# -   alpha: transparency. Add mean reference:

ax.axvline(np.mean(data), color="red",
           linestyle="--", label="Mean")
ax.legend()

# Too few bins can hide detail; too many can make the chart noisy.

# 14. Bar chart — ax.bar() / ax.barh()

# Purpose: compares values across discrete categories.

subjects = ["Maths", "Physics", "Python", "DBMS"]
marks = [85, 78, 92, 74]

# fig, ax = plt.subplots()
bars = ax.bar(subjects, marks, color="teal")
ax.bar_label(bars, padding=3)
ax.set_title("Subject-wise Marks")
ax.set_xlabel("Subject")
ax.set_ylabel("Marks")
plt.show()

# -   bar(categories, values): vertical bars.
# -   barh(categories, values): horizontal bars.
# -   bar_label(bars): writes values on bars.

# Grouped bar pattern:

x = np.arange(len(categories))
width = 0.35
ax.bar(x - width/2, values_a, width, label="A")
ax.bar(x + width/2, values_b, width, label="B")
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend()

# Stacked bar pattern:

ax.bar(categories, values_a, label="A")
ax.bar(categories, values_b, bottom=values_a, label="B")
ax.legend()

# 15. Histogram vs bar chart — very important

# Histogram: - Continuous numerical data. - Bars represent numeric
# intervals/bins. - Bars normally touch. - Example: marks distribution,
# heights, temperatures.

# Bar chart: - Discrete categories. - Bars represent independent
# categories. - Bars normally have gaps. - Example: students per branch,
# marks per subject, sales by product.

# 16. Multiple subplots — plt.subplots()

# Purpose: places multiple independent Axes in one Figure; useful for
# dashboards and comparisons.

x = np.linspace(0, 10, 100)
fig, axes = plt.subplots(2, 2, figsize=(10, 7))

# axes[0, 0].plot(x, np.sin(x))
# axes[0, 0].set_title("Sine")
# axes[0, 1].plot(x, np.cos(x))
# axes[0, 1].set_title("Cosine")
# axes[1, 0].bar(["A", "B", "C"], [3, 7, 5])
# axes[1, 0].set_title("Bar")
# axes[1, 1].scatter(np.random.rand(30), np.random.rand(30))
# axes[1, 1].set_title("Scatter")

fig.suptitle("Multiple Charts")
plt.tight_layout()
plt.show()

# -   plt.subplots(nrows, ncols, figsize=(width,height)) creates the grid.
# -   axes[0,0]: top-left; axes[0,1]: top-right; axes[1,0]: bottom-left;
# axes[1,1]: bottom-right.
# -   fig.suptitle(): overall title.
# -   ax.set_title(): title of one subplot.
# -   tight_layout(): adjusts spacing.
# -   sharex=True: subplots share x-axis. For a 1×2 grid, use axes[0] and
# axes[1]; for a 2×2 grid, use row and column indices.

# 17. Heat map — Experiment 9 case study

# A heat map displays a 2-D matrix using colour intensity. imshow()
# displays the matrix as an image.

heatwave_risk = np.array([
    [25, 35, 48, 55],
    [30, 42, 50, 65],
    [20, 38, 58, 72],
    [28, 45, 62, 80]
])

# fig, ax = plt.subplots()
im = ax.imshow(heatwave_risk, cmap="YlOrRd")
plt.colorbar(im, ax=ax, label="Heatwave Risk Index")
ax.set_title("Regional Heatwave Risk")
ax.set_xlabel("Region Column")
ax.set_ylabel("Region Row")

for i in range(heatwave_risk.shape[0]):
    for j in range(heatwave_risk.shape[1]):
        ax.text(j, i, str(heatwave_risk[i, j]),
                ha="center", va="center")
plt.show()

# -   imshow(matrix): displays 2-D matrix as heat map.
# -   colorbar(): explains colour-to-value mapping.
# -   ax.text(): writes values inside cells.

# 18. Annotations, thresholds and saving — Experiment 9

ax.axhline(40, color="red", linestyle="--", label="Threshold")

ax.annotate("Maximum", xy=(day, temperature),
            xytext=(day + 1, temperature + 2),
            arrowprops=dict(arrowstyle="->"))

ax.text(x_position, y_position, "Text")

plt.savefig("chart.png", dpi=300, bbox_inches="tight")

# axhline() adds a horizontal reference/threshold; annotate() adds a note
# with an arrow; text() writes text at a coordinate; savefig() saves the
# figure. Common formats: PNG, JPG, PDF, SVG. Save before show() for
# reliable results in many workflows.

# 19. Quick function lookup

# -   plt.subplots() → creates Figure and Axes.
# -   ax.plot(x,y) → line plot.
# -   ax.pie(values) → pie chart.
# -   ax.violinplot(data) → violin plot.
# -   ax.scatter(x,y) → scatter plot.
# -   ax.fill_between(x,y) → area plot.
# -   ax.contour(X,Y,Z) → contour lines.
# -   ax.contourf(X,Y,Z) → filled contour.
# -   ax.quiver(X,Y,U,V) → vector arrows.
# -   ax.hist(data) → histogram.
# -   ax.bar(x,height) → vertical bar chart.
# -   ax.barh(y,width) → horizontal bar chart.
# -   np.meshgrid(x,y) → coordinate matrices.
# -   ax.imshow(matrix) → heat map.
# -   plt.colorbar() → colour scale.
# -   plt.tight_layout() → adjusts subplot spacing.
# -   plt.savefig() → saves figure.
# -   plt.show() → displays figure.

# 20. Which graph should I use?

# -   Trend over time → Line plot.
# -   Parts of a whole → Pie chart.
# -   Distribution shape/density → Violin plot.
# -   Relationship between two numbers → Scatter plot.
# -   Magnitude/area under curve → Area plot.
# -   2-D function Z=f(X,Y) → Contour plot.
# -   Direction and magnitude of vectors → Quiver plot.
# -   Frequency distribution of numbers → Histogram.
# -   Compare discrete categories → Bar chart.
# -   Several charts in one figure → Subplots.
# -   Matrix values represented by colour → Heat map.

# 21. Important exam differences

# 1.  Figure vs Axes: Figure is the complete canvas; Axes is an individual
# plotting area.
# 2.  Axes vs Axis: Axes is the graph area; Axis is an x-axis or y-axis.
# 3.  contour() vs contourf(): lines only vs filled regions.
# 4.  Histogram vs bar: numeric intervals vs categories.
# 5.  Scatter vs line: separate points vs connected points.
# 6.  Violin vs box: density/shape vs quartiles, median, whiskers and
# potential outliers.
# 7.  fill_between() vs stackplot(): fills between curves/baseline vs
# stacks multiple series.
# 8.  show() vs savefig(): displays vs saves.
# 9.  set_title() vs suptitle(): one Axes title vs whole Figure title.
# 10. alpha: transparency; useful for overlapping points and filled areas.

# 22. Common mistakes / exam traps

# -   Import correctly: import matplotlib.pyplot as plt.
# -   Create fig, ax with plt.subplots() before object-oriented plotting.
# -   Use ax.set_title(), ax.set_xlabel(), ax.set_ylabel() with Axes.
# -   A legend needs labelled plotted series.
# -   Use np.meshgrid() before evaluating 2-D functions for
# contour/quiver.
# -   X,Y,Z or X,Y,U,V must have compatible shapes.
# -   contourf() needs X,Y,Z; quiver() needs X,Y,U,V.
# -   Pie values and labels should have matching lengths.
# -   Bar categories and values should have matching lengths.
# -   Scatter x and y should have matching lengths.
# -   Histogram is for numerical data; bins control grouping.
# -   Violin plot expects numerical data grouped into datasets.
# -   For subplots, use the correct axes index.
# -   tight_layout() prevents title/label overlap.
# -   Add title and axis labels; add legend when multiple series are
# shown.

# 23. Experiment 9 — complete coverage checklist

# Core theory/practical topics: 1. Matplotlib introduction and basic
# workflow. 2. Line plot using plot(). 3. Bar chart and pie chart. 4.
# Histogram. 5. Scatter plot. 6. Area plot using fill_between(). 7. Violin
# plot. 8. Meshgrid. 9. Contour plot. 10. Quiver/vector-field plot. 11.
# Multiple subplots.

# Additional Experiment 9 applications: - Load CSV datasets with Pandas
# and visualize them using Matplotlib. - Tips dataset: bar, pie,
# histogram, violin and a subplot dashboard. - Flights dataset: line
# trend, area plot and contour plot. - Auto MPG: scatter plot with colour
# mapped to model year and a colorbar. - Climate case study: temperature
# trend, threshold line, annotation, heat-stress trend, heat map, cell
# labels, subplots and saving figures.

# The PPT’s Matplotlib chart list is: line, pie, violin, scatter, area,
# contour, quiver, histogram, bar, meshgrid and subplots. Experiment 9
# additionally practices heat maps (imshow), annotations, threshold lines,
# CSV-based visualizations and saving figures.

# 24. One-minute final revision

# Standard pattern:

# fig, ax = plt.subplots()
ax.GRAPH_FUNCTION(...)
ax.set_title(...)
ax.set_xlabel(...)
ax.set_ylabel(...)
ax.legend()       # when multiple labelled series
ax.grid(alpha=0.3)
plt.show()

# Graph function mapping: - plot → line - pie → part-to-whole - violinplot
# → distribution shape - scatter → relationship - fill_between → area -
# contourf → filled Z=f(X,Y) - quiver → vector arrows - hist → frequency
# distribution - bar / barh → category comparison - meshgrid → coordinate
# grid - subplots → multiple charts - imshow → heat map

# Meshgrid chain: x,y → X,Y=np.meshgrid(x,y) → Z=f(X,Y) → contourf(X,Y,Z).
# Vector chain: x,y → X,Y → U,V → quiver(X,Y,U,V). Core principle: choose
# the chart according to the question the data needs to answer.
