#!/usr/bin/env python3
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import sys


def main(csv_file):
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        print(f"Hata: {csv_file} bulunamadı!")
        sys.exit(1)

    print("=" * 50)
    print(f"Statistics Summary: {csv_file}")
    print("=" * 50)

    metrics = ['GC_Content_Pct', 'Length', 'Mean_Quality']

    for metric in metrics:
        mean_val = df[metric].mean()
        median_val = df[metric].median()
        min_val = df[metric].min()
        max_val = df[metric].max()

        print(f"--- {metric} ---")
        print(f"  Mean   : {mean_val:.2f}")
        print(f"  Median : {median_val:.2f}")
        print(f"  Min-Max: {min_val:.2f} - {max_val:.2f}\n")

    sns.set_theme(style="whitegrid")

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    sns.histplot(df['GC_Content_Pct'], bins=50, kde=True, color='skyblue', ax=axes[0])
    axes[0].set_title('GC Content Distribution', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('GC Percentage (%)')
    axes[0].set_ylabel('Frequency')

    sns.histplot(df['Length'], bins=50, kde=True, color='salmon', ax=axes[1])
    axes[1].set_title('Read Length Distribution', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Length (bp)')
    axes[1].set_ylabel('Frequency')

    sns.histplot(df['Mean_Quality'], bins=50, kde=True, color='lightgreen', ax=axes[2])
    axes[2].set_title('Mean Quality Score Distribution', fontsize=14, fontweight='bold')
    axes[2].set_xlabel('Phred Quality Score')
    axes[2].set_ylabel('Frequency')

    plt.tight_layout()

    out_png = csv_file.replace('.csv', '_distributions.png')
    plt.savefig(out_png, dpi=300)
    print(f"Distribution plots saved to -> {out_png}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python visualize_stats.py <filename.csv>")
        sys.exit(1)

    main(sys.argv[1])