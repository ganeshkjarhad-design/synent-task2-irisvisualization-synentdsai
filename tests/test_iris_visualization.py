"""Automated tests for Task 2: Iris Data Visualization."""

from pathlib import Path
import sys

TASK_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TASK_DIR / "src"))

from iris_visualization import (  # noqa: E402
    EXPECTED_COLUMNS,
    FEATURE_COLUMNS,
    compute_summary_statistics,
    load_iris_data,
    run_pipeline,
)


def test_iris_dataset_loads_with_expected_columns():
    df = load_iris_data(TASK_DIR / "data" / "Iris.csv")
    assert df.shape == (150, 6)
    assert list(df.columns) == EXPECTED_COLUMNS
    assert df.isnull().sum().sum() == 0


def test_summary_statistics_and_species():
    df = load_iris_data(TASK_DIR / "data" / "Iris.csv")
    stats = compute_summary_statistics(df)

    assert stats["rows"] == 150
    assert stats["species_counts"] == {
        "Iris-setosa": 50,
        "Iris-versicolor": 50,
        "Iris-virginica": 50,
    }
    assert list(stats["overall_stats"].columns) == FEATURE_COLUMNS
    assert stats["correlations"].loc["PetalLengthCm", "PetalWidthCm"] > 0.9


def test_charts_and_report_generated():
    run_pipeline(TASK_DIR)

    required_charts = [
        TASK_DIR / "charts" / "iris_bar_chart.png",
        TASK_DIR / "charts" / "iris_histogram.png",
        TASK_DIR / "charts" / "iris_scatter_plot.png",
    ]
    for chart in required_charts:
        assert chart.exists(), f"Missing chart: {chart}"
        assert chart.stat().st_size > 10_000, f"Chart file appears empty: {chart}"

    report_path = TASK_DIR / "reports" / "iris_visualization_report.md"
    assert report_path.exists()
    content = report_path.read_text(encoding="utf-8")
    assert "Iris-setosa" in content
    assert "Key Observations" in content
