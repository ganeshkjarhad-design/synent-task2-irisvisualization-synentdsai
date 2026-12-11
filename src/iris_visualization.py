"""
Task 2: Iris Data Visualization Pipeline.

Loads the Iris flower dataset, computes overall and species-level summary
statistics, compares all four morphological measurements, generates three
publication-quality Matplotlib/Seaborn charts, and writes a findings report.
"""

from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


FEATURE_COLUMNS = [
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm",
]
EXPECTED_COLUMNS = ["Id", *FEATURE_COLUMNS, "Species"]

SPECIES_PALETTE = {
    "Iris-setosa": "#264653",
    "Iris-versicolor": "#2a9d8f",
    "Iris-virginica": "#e76f51",
}


def load_iris_data(csv_path: Path | str) -> pd.DataFrame:
    """Load the Iris CSV file and validate its schema."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found at: {path}")

    df = pd.read_csv(path)
    missing_cols = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Iris dataset is missing expected columns: {missing_cols}")

    return df


def compute_summary_statistics(df: pd.DataFrame) -> dict[str, Any]:
    """Compute overall descriptive statistics, species counts, and per-species means/stds."""
    overall_stats = df[FEATURE_COLUMNS].describe().round(3)
    species_counts = df["Species"].value_counts().to_dict()
    species_means = df.groupby("Species")[FEATURE_COLUMNS].mean().round(3)
    species_stds = df.groupby("Species")[FEATURE_COLUMNS].std().round(3)
    correlations = df[FEATURE_COLUMNS].corr().round(3)

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "species_list": sorted(df["Species"].unique().tolist()),
        "species_counts": {str(k): int(v) for k, v in species_counts.items()},
        "overall_stats": overall_stats,
        "species_means": species_means,
        "species_stds": species_stds,
        "correlations": correlations,
    }


def create_bar_chart(df: pd.DataFrame, output_path: Path | str) -> Path:
    """Create a grouped bar chart comparing average sepal and petal measurements per species."""
    sns.set_theme(style="whitegrid")
    melted = df.melt(
        id_vars="Species",
        value_vars=FEATURE_COLUMNS,
        var_name="Feature",
        value_name="Centimeters",
    )
    feature_labels = {
        "SepalLengthCm": "Sepal Length",
        "SepalWidthCm": "Sepal Width",
        "PetalLengthCm": "Petal Length",
        "PetalWidthCm": "Petal Width",
    }
    melted["Feature"] = melted["Feature"].map(feature_labels)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=melted,
        x="Feature",
        y="Centimeters",
        hue="Species",
        palette=SPECIES_PALETTE,
        errorbar="sd",
        capsize=0.08,
        ax=ax,
    )
    ax.set_title("Mean Iris Measurements by Species (with Standard Deviation)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Morphological Feature", fontsize=11)
    ax.set_ylabel("Mean Measurement (cm)", fontsize=11)
    ax.legend(title="Species", frameon=True)

    for container in ax.containers:
        if hasattr(container, "datavalues"):
            ax.bar_label(container, fmt="%.2f", fontsize=8, padding=3)

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def create_histogram(df: pd.DataFrame, output_path: Path | str) -> Path:
    """Create a 2x2 grid of histograms with KDE curves for all four Iris features."""
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    titles = {
        "SepalLengthCm": "Sepal Length Distribution (cm)",
        "SepalWidthCm": "Sepal Width Distribution (cm)",
        "PetalLengthCm": "Petal Length Distribution (cm)",
        "PetalWidthCm": "Petal Width Distribution (cm)",
    }

    for ax, col in zip(axes.flat, FEATURE_COLUMNS):
        sns.histplot(
            data=df,
            x=col,
            hue="Species",
            palette=SPECIES_PALETTE,
            kde=True,
            bins=15,
            alpha=0.55,
            ax=ax,
        )
        ax.set_title(titles[col], fontsize=12, fontweight="bold")
        ax.set_xlabel(col)
        ax.set_ylabel("Frequency")

    fig.suptitle("Iris Feature Distributions Across Species", fontsize=15, fontweight="bold", y=0.99)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def create_scatter_plot(df: pd.DataFrame, output_path: Path | str) -> Path:
    """Create side-by-side scatter plots for Sepal and Petal dimensions by species."""
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    sns.scatterplot(
        data=df,
        x="SepalLengthCm",
        y="SepalWidthCm",
        hue="Species",
        style="Species",
        palette=SPECIES_PALETTE,
        s=85,
        alpha=0.85,
        ax=axes[0],
    )
    axes[0].set_title("Sepal Length vs. Sepal Width", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Sepal Length (cm)")
    axes[0].set_ylabel("Sepal Width (cm)")

    sns.scatterplot(
        data=df,
        x="PetalLengthCm",
        y="PetalWidthCm",
        hue="Species",
        style="Species",
        palette=SPECIES_PALETTE,
        s=85,
        alpha=0.85,
        ax=axes[1],
    )
    axes[1].set_title("Petal Length vs. Petal Width", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Petal Length (cm)")
    axes[1].set_ylabel("Petal Width (cm)")

    fig.suptitle("Iris Species Separation: Sepal vs. Petal Dimensions", fontsize=15, fontweight="bold", y=1.01)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return path


def _df_to_markdown(df: pd.DataFrame) -> str:
    """Convert a DataFrame (including index) to a clean GitHub-flavored Markdown table."""
    cols = ["Index", *[str(c) for c in df.columns]]
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join(["---"] * len(cols)) + " |"
    rows = []
    for idx, row in df.iterrows():
        vals = [str(idx), *[f"{v:.3f}" if isinstance(v, float) else str(v) for v in row]]
        rows.append("| " + " | ".join(vals) + " |")
    return "\n".join([header, sep, *rows])


def generate_iris_report(stats: dict[str, Any], report_path: Path | str) -> Path:
    """Write a markdown report with actual summary statistics, 6 observations, and conclusion."""
    means = stats["species_means"]
    stds = stats["species_stds"]
    overall = stats["overall_stats"]
    corr = stats["correlations"]

    overall_table = _df_to_markdown(overall)
    means_table = _df_to_markdown(means)
    stds_table = _df_to_markdown(stds)
    corr_table = _df_to_markdown(corr)

    petal_len_corr = corr.loc["PetalLengthCm", "PetalWidthCm"]
    sepal_petal_corr = corr.loc["SepalLengthCm", "PetalLengthCm"]

    report_text = f"""# Task 2: Iris Dataset – Data Visualization & Analysis Report

## 1. Dataset Overview
- **Source:** Kaggle (`uciml/iris`) – `data/Iris.csv`
- **Rows:** {stats['rows']} | **Columns:** {stats['columns']}
- **Columns:** {', '.join(f'`{c}`' for c in stats['column_names'])}
- **Species Distribution:** {', '.join(f'`{sp}` ({cnt})' for sp, cnt in stats['species_counts'].items())}

## 2. Overall Summary Statistics
{overall_table}

## 3. Feature Comparison by Species (Mean Values in cm)
{means_table}

### Standard Deviation by Species (cm)
{stds_table}

### Feature Correlation Matrix (Pearson)
{corr_table}

## 4. Visual Charts Generated
- `charts/iris_bar_chart.png`: Grouped mean measurements (with SD error bars) across all four features.
- `charts/iris_histogram.png`: Feature distributions and KDE density curves for each species.
- `charts/iris_scatter_plot.png`: Sepal Length vs. Sepal Width and Petal Length vs. Petal Width scatter plots.

## 5. Key Observations (Based on Actual Results)
1. **Balanced Dataset:** Each of the three species (`Iris-setosa`, `Iris-versicolor`, `Iris-virginica`) has exactly **50 samples** (150 total), with zero missing values.
2. **Clear Linear Separation of `Iris-setosa`:** `Iris-setosa` has dramatically smaller petals—averaging **{means.loc['Iris-setosa', 'PetalLengthCm']:.2f} cm** in petal length and **{means.loc['Iris-setosa', 'PetalWidthCm']:.2f} cm** in petal width—forming an isolated cluster in both the histograms and scatter plots.
3. **Strongest Feature Correlation:** `PetalLengthCm` and `PetalWidthCm` exhibit a very strong positive correlation (**r = {petal_len_corr:.3f}**), followed by `SepalLengthCm` and `PetalLengthCm` (**r = {sepal_petal_corr:.3f}**).
4. **Widest Sepals Belong to `Iris-setosa`:** Unlike the other three features where `Iris-virginica` has the highest mean, `Iris-setosa` records the largest average sepal width (**{means.loc['Iris-setosa', 'SepalWidthCm']:.2f} cm**) compared to `Iris-virginica` (**{means.loc['Iris-virginica', 'SepalWidthCm']:.2f} cm**) and `Iris-versicolor` (**{means.loc['Iris-versicolor', 'SepalWidthCm']:.2f} cm**).
5. **Species Overlap in Sepal Dimensions:** `Iris-versicolor` and `Iris-virginica` overlap noticeably in `SepalLengthCm` ({means.loc['Iris-versicolor', 'SepalLengthCm']:.2f} cm vs. {means.loc['Iris-virginica', 'SepalLengthCm']:.2f} cm) and `SepalWidthCm` ({means.loc['Iris-versicolor', 'SepalWidthCm']:.2f} cm vs. {means.loc['Iris-virginica', 'SepalWidthCm']:.2f} cm), making sepal measurements alone insufficient for clean separation.
6. **Petal Measurements Drive Classification:** `Iris-virginica` has the largest petals (mean length **{means.loc['Iris-virginica', 'PetalLengthCm']:.2f} cm**, mean width **{means.loc['Iris-virginica', 'PetalWidthCm']:.2f} cm**), while `Iris-versicolor` sits cleanly in the middle (**{means.loc['Iris-versicolor', 'PetalLengthCm']:.2f} cm** and **{means.loc['Iris-versicolor', 'PetalWidthCm']:.2f} cm**), with only slight boundary overlap.

## 6. Conclusion
Visualizing the Iris dataset across bar charts, histograms, and scatter plots demonstrates that **petal length and petal width are the most informative features** for distinguishing the three Iris species. `Iris-setosa` is completely separable from the other two species, whereas `Iris-versicolor` and `Iris-virginica` show minor overlap in petal dimensions and substantial overlap in sepal dimensions.
"""
    path = Path(report_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report_text, encoding="utf-8")
    return path


def run_pipeline(base_dir: Path | str = ".") -> dict[str, Any]:
    """Execute the full Task 2 visualization and reporting pipeline."""
    root = Path(base_dir)
    df = load_iris_data(root / "data" / "Iris.csv")
    stats = compute_summary_statistics(df)
    create_bar_chart(df, root / "charts" / "iris_bar_chart.png")
    create_histogram(df, root / "charts" / "iris_histogram.png")
    create_scatter_plot(df, root / "charts" / "iris_scatter_plot.png")
    generate_iris_report(stats, root / "reports" / "iris_visualization_report.md")
    return stats


if __name__ == "__main__":
    summary = run_pipeline(Path(__file__).resolve().parent.parent)
    print("Task 2 complete! Species:", summary["species_counts"])
