# Task 2: Iris Dataset – Data Visualization & Analysis Report

## 1. Dataset Overview
- **Source:** Kaggle (`uciml/iris`) – `data/Iris.csv`
- **Rows:** 150 | **Columns:** 6
- **Columns:** `Id`, `SepalLengthCm`, `SepalWidthCm`, `PetalLengthCm`, `PetalWidthCm`, `Species`
- **Species Distribution:** `Iris-setosa` (50), `Iris-versicolor` (50), `Iris-virginica` (50)

## 2. Overall Summary Statistics
| Index | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
| --- | --- | --- | --- | --- |
| count | 150.000 | 150.000 | 150.000 | 150.000 |
| mean | 5.843 | 3.054 | 3.759 | 1.199 |
| std | 0.828 | 0.434 | 1.764 | 0.763 |
| min | 4.300 | 2.000 | 1.000 | 0.100 |
| 25% | 5.100 | 2.800 | 1.600 | 0.300 |
| 50% | 5.800 | 3.000 | 4.350 | 1.300 |
| 75% | 6.400 | 3.300 | 5.100 | 1.800 |
| max | 7.900 | 4.400 | 6.900 | 2.500 |

## 3. Feature Comparison by Species (Mean Values in cm)
| Index | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
| --- | --- | --- | --- | --- |
| Iris-setosa | 5.006 | 3.418 | 1.464 | 0.244 |
| Iris-versicolor | 5.936 | 2.770 | 4.260 | 1.326 |
| Iris-virginica | 6.588 | 2.974 | 5.552 | 2.026 |

### Standard Deviation by Species (cm)
| Index | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
| --- | --- | --- | --- | --- |
| Iris-setosa | 0.352 | 0.381 | 0.174 | 0.107 |
| Iris-versicolor | 0.516 | 0.314 | 0.470 | 0.198 |
| Iris-virginica | 0.636 | 0.322 | 0.552 | 0.275 |

### Feature Correlation Matrix (Pearson)
| Index | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
| --- | --- | --- | --- | --- |
| SepalLengthCm | 1.000 | -0.109 | 0.872 | 0.818 |
| SepalWidthCm | -0.109 | 1.000 | -0.421 | -0.357 |
| PetalLengthCm | 0.872 | -0.421 | 1.000 | 0.963 |
| PetalWidthCm | 0.818 | -0.357 | 0.963 | 1.000 |

## 4. Visual Charts Generated
- `charts/iris_bar_chart.png`: Grouped mean measurements (with SD error bars) across all four features.
- `charts/iris_histogram.png`: Feature distributions and KDE density curves for each species.
- `charts/iris_scatter_plot.png`: Sepal Length vs. Sepal Width and Petal Length vs. Petal Width scatter plots.

## 5. Key Observations (Based on Actual Results)
1. **Balanced Dataset:** Each of the three species (`Iris-setosa`, `Iris-versicolor`, `Iris-virginica`) has exactly **50 samples** (150 total), with zero missing values.
2. **Clear Linear Separation of `Iris-setosa`:** `Iris-setosa` has dramatically smaller petals—averaging **1.46 cm** in petal length and **0.24 cm** in petal width—forming an isolated cluster in both the histograms and scatter plots.
3. **Strongest Feature Correlation:** `PetalLengthCm` and `PetalWidthCm` exhibit a very strong positive correlation (**r = 0.963**), followed by `SepalLengthCm` and `PetalLengthCm` (**r = 0.872**).
4. **Widest Sepals Belong to `Iris-setosa`:** Unlike the other three features where `Iris-virginica` has the highest mean, `Iris-setosa` records the largest average sepal width (**3.42 cm**) compared to `Iris-virginica` (**2.97 cm**) and `Iris-versicolor` (**2.77 cm**).
5. **Species Overlap in Sepal Dimensions:** `Iris-versicolor` and `Iris-virginica` overlap noticeably in `SepalLengthCm` (5.94 cm vs. 6.59 cm) and `SepalWidthCm` (2.77 cm vs. 2.97 cm), making sepal measurements alone insufficient for clean separation.
6. **Petal Measurements Drive Classification:** `Iris-virginica` has the largest petals (mean length **5.55 cm**, mean width **2.03 cm**), while `Iris-versicolor` sits cleanly in the middle (**4.26 cm** and **1.33 cm**), with only slight boundary overlap.

## 6. Conclusion
Visualizing the Iris dataset across bar charts, histograms, and scatter plots demonstrates that **petal length and petal width are the most informative features** for distinguishing the three Iris species. `Iris-setosa` is completely separable from the other two species, whereas `Iris-versicolor` and `Iris-virginica` show minor overlap in petal dimensions and substantial overlap in sepal dimensions.
