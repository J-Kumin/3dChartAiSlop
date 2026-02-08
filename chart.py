import argparse
import os
import pandas as pd
import plotly.express as px


def load_csv(path: str = 'letriangle.csv') -> pd.DataFrame:
    """Load a semicolon-separated CSV with comma decimals into a DataFrame."""
    df = pd.read_csv(path, sep=';', decimal=',', encoding='latin-1')
    return df


def plot_3d(df: pd.DataFrame, show: bool = True, save_path: str | None = None):
    """Create a 3D scatter plot from the first three columns of `df`.

    - Uses the first three columns as X, Y, Z.
    - Saves an interactive HTML file if `save_path` is provided.
    - If `show` is True the plot will be opened (Plotly behavior).
    """
    cols = list(df.columns)
    if len(cols) < 3:
        raise ValueError('CSV must contain at least three columns to plot')

    x_col, y_col, z_col = cols[:3]

    # Ensure numeric Z (and X/Y if appropriate)
    df[z_col] = pd.to_numeric(df[z_col].astype(str).str.replace(',', '.'), errors='coerce')
    df[x_col] = pd.to_numeric(df[x_col].astype(str).str.replace(',', '.'), errors='coerce')
    df[y_col] = pd.to_numeric(df[y_col].astype(str).str.replace(',', '.'), errors='coerce')

    fig = px.scatter_3d(df, x=x_col, y=y_col, z=z_col, color=z_col, opacity=0.8,
                        title='3D Scatter Plot')

    if save_path:
        # ensure directory exists
        os.makedirs(os.path.dirname(save_path) or '.', exist_ok=True)
        fig.write_html(save_path)

    if show:
        fig.show()

    return fig


def main():
    p = argparse.ArgumentParser(description='Create a 3D scatter plot from CSV')
    p.add_argument('--file', '-f', default='letriangle.csv', help='Path to CSV file')
    p.add_argument('--save', '-s', help='Save interactive HTML to this path')
    args = p.parse_args()

    df = load_csv(args.file)
    plot_3d(df, show=True, save_path=args.save)


if __name__ == '__main__':
    main()