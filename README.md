# Iris Dataset – Data Visualization

**Synent Technologies – Data Science Internship | Task 2**

---

## 1. Project Title
**Iris Flower Dataset – Pattern Discovery & Data Visualization**

## 2. Internship Task Number
**Task 2:** Data Visualization (`synent-task2-irisvisualization-synentdsai`)

## 3. Problem Statement
Numerical tables alone obscure how flower species cluster or overlap across morphological dimensions. We need clear, reproducible visual comparisons across sepal and petal measurements to identify the features that best separate *Iris-setosa*, *Iris-versicolor*, and *Iris-virginica*.

## 4. Objective
- Load and inspect all columns of the Iris dataset (`data/Iris.csv`).
- Compute overall and per-species summary statistics and Pearson correlations.
- Create and save a grouped bar chart, feature histograms, and scatter plots comparing sepal and petal length and width.
- Document data-backed observations and conclusions.

## 5. Dataset Source
- **Official Source:** [Kaggle – UCI Iris Dataset (`uciml/iris`)](https://www.kaggle.com/datasets/uciml/iris)
- **File:** `data/Iris.csv` (`150` rows × `6` columns, `0` missing values)

## 6. Dataset Description
| Column | Description |
|---|---|
| `Id` | Sample ID (`1` to `150`) |
| `SepalLengthCm` | Sepal length in centimeters |
| `SepalWidthCm` | Sepal width in centimeters |
| `PetalLengthCm` | Petal length in centimeters |
| `PetalWidthCm` | Petal width in centimeters |
| `Species` | Flower species (`Iris-setosa`, `Iris-versicolor`, `Iris-virginica`) |

## 7. Tools and Technologies
- Python 3.11.9
- Pandas 2.2.3 & NumPy 2.4.6
- Matplotlib 3.11.2 & Seaborn 0.13.2
- Jupyter Notebook (`nbformat` / `nbclient`)
- Pytest 9.2.0

## 8. Folder Structure
```text
Task2_Iris_Data_Visualization/
├── charts/
│   ├── iris_bar_chart.png
│   ├── iris_histogram.png
│   └── iris_scatter_plot.png
├── data/
│   └── Iris.csv
├── notebooks/
│   └── Iris_Data_Visualization.ipynb
├── reports/
│   ├── iris_visualization_report.md
│   └── testing_report.md
├── src/
│   └── iris_visualization.py
├── tests/
│   └── test_iris_visualization.py
├── .gitignore
├── README.md
└── requirements.txt
```

## 9. Implementation Steps
1. Loaded `data/Iris.csv` and validated all 6 expected columns and 150 rows.
2. Computed overall descriptive statistics (`describe()`), species counts (`50` each), per-species means/standard deviations, and Pearson correlations.
3. Generated `charts/iris_bar_chart.png` comparing average measurements across species with standard-deviation error bars.
4. Generated `charts/iris_histogram.png` as a 2×2 histogram + KDE grid for all four measurements.
5. Generated `charts/iris_scatter_plot.png` comparing Sepal Length vs. Sepal Width alongside Petal Length vs. Petal Width.
6. Exported all computed tables and observations to `reports/iris_visualization_report.md`.

## 10. Data Visualizations

### Grouped Feature Comparison (Bar Chart)
![Iris Mean Measurements Bar Chart](charts/iris_bar_chart.png)

### Feature Distributions (Histogram & KDE)
![Iris Feature Histograms](charts/iris_histogram.png)

### Species Separation (Scatter Plots)
![Iris Scatter Plot](charts/iris_scatter_plot.png)

## 11. Actual Results (Species Means in cm)
| Species | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
|---|---:|---:|---:|---:|
| `Iris-setosa` | 5.006 | 3.418 | 1.464 | 0.244 |
| `Iris-versicolor` | 5.936 | 2.770 | 4.260 | 1.326 |
| `Iris-virginica` | 6.588 | 2.974 | 5.552 | 2.026 |

## 12. Key Findings
1. **Balanced Dataset:** Exactly 50 samples per species (`150` total), with `0` missing values and `0` duplicates.
2. **Iris-setosa Isolation:** *Iris-setosa* has dramatically smaller petals (`1.46 cm` length, `0.24 cm` width) and forms a completely isolated cluster.
3. **Strongest Correlation:** `PetalLengthCm` and `PetalWidthCm` show a strong positive correlation (**r = 0.963**), followed by `SepalLengthCm` and `PetalLengthCm` (**r = 0.872**).
4. **Widest Sepals in Iris-setosa:** *Iris-setosa* averages the widest sepals (`3.42 cm`) despite having the shortest sepal length (`5.01 cm`).
5. **Sepal Overlap vs. Petal Separation:** *Iris-versicolor* and *Iris-virginica* overlap substantially on sepal dimensions (`5.94 cm` vs. `6.59 cm`), whereas petal dimensions separate them with minimal boundary overlap.

## 13. Conclusion
Visual and statistical analysis shows that **petal length and petal width are the strongest features for distinguishing Iris species**, cleanly isolating *Iris-setosa* and largely separating *Iris-versicolor* from *Iris-virginica*.

## 14. Installation Instructions
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 15. How to Run the Notebook & Script
Run the visualization pipeline directly:
```bash
python src/iris_visualization.py
```
Or open `notebooks/Iris_Data_Visualization.ipynb` in Jupyter:
```bash
jupyter notebook notebooks/Iris_Data_Visualization.ipynb
```

## 16. Testing Instructions
Run the automated Pytest suite from inside `Task2_Iris_Data_Visualization/`:
```bash
python -m pytest tests -v
```
See `reports/testing_report.md` for full test results.

## 17. References
- Kaggle Iris Dataset: https://www.kaggle.com/datasets/uciml/iris
- Matplotlib Documentation: https://matplotlib.org/stable/
- Seaborn Documentation: https://seaborn.pydata.org/
