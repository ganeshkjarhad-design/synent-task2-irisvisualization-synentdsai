# Testing Report – Task 2: Iris Data Visualization

- **Test Runner:** `pytest 9.2.0` (`Python 3.11.9`)
- **Command Run:** `python -m pytest Task2_Iris_Data_Visualization/tests -v` (also verified in full workspace run: `10 passed in 4.93s`)
- **Notebook Verification:** `Iris_Data_Visualization.ipynb` executed end-to-end (`17` cells, 0 errors)

## Test Cases Executed
| Test Case | Purpose | Result |
|---|---|---|
| `test_iris_dataset_loads_with_expected_columns` | Verifies `data/Iris.csv` loads `(150, 6)` with all expected columns and 0 missing values | PASSED |
| `test_summary_statistics_and_species` | Verifies 50 samples per species, overall `describe()` columns, and `PetalLengthCm`/`PetalWidthCm` correlation (`> 0.9`) | PASSED |
| `test_charts_and_report_generated` | Verifies `iris_bar_chart.png`, `iris_histogram.png`, `iris_scatter_plot.png`, and `reports/iris_visualization_report.md` are created and non-empty | PASSED |

**Status:** ALL 3 TESTS PASSED
