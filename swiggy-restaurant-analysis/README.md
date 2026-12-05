# Swiggy Restaurant Data Analysis

An exploratory data-analysis project for Swiggy restaurant listings. The analysis cleans restaurant-level data and studies restaurant coverage, cities, chains, cuisines, ratings, prices, popularity, and value for money through summary tables and visualizations.

## Project Goals

This project is intended to answer questions such as:

- Which cities contain the most restaurants?
- Which restaurant names appear most often and may represent chains?
- Which cuisines are most common?
- How are restaurant ratings distributed?
- How do ratings and average cost vary by city and cuisine?
- Is there a relationship between restaurant cost and rating?
- Which restaurants provide highly rated, budget-friendly options?
- Which cities offer the strongest rating-to-cost value?

The main workflow is implemented in [`Notebooks/swiggy_restaurant_analysis_main.py`](Notebooks/swiggy_restaurant_analysis_main.py). Although the file is stored in the `Notebooks` directory, it is a Python script exported from Google Colab rather than a native `.ipynb` notebook.

## Repository Structure

```text
.
├── README.md
├── app.py                         # Streamlit dashboard entrypoint
├── requirements.txt               # Dashboard dependencies
├── data/
│   ├── cuisine_analysis.csv       # Exploded cuisine-level data
│   ├── swiggy_clean.csv           # Cleaned restaurant-level data
│   └── Raw/
│       └── swiggy.csv             # Raw input dataset
└── Notebooks/
    └── swiggy_restaurant_analysis_main.py
```

The two CSV files directly under `data/` are cleaned/exported analysis artifacts. Running the script as currently written from `data/Raw/` creates new copies in `data/Raw/`, because output paths are relative to the process working directory.

## Live Dashboard

The deployed Streamlit dashboard is available at:

https://swiggy-restaurant-analysis-z5y6srudyshzsz84yaua9h.streamlit.app/

Use the sidebar to filter by city, cuisine, minimum rating, maximum average cost, and whether unrated restaurants are included. The dashboard includes overview charts, city comparisons, cuisine comparisons, and a searchable restaurant table.

## Requirements

- Python 3.9 or newer recommended
- A working Python environment
- The raw input file at `data/Raw/swiggy.csv`
- A display backend for charts when running interactively

Python packages used by the script:

- `pandas` for loading, cleaning, transforming, and aggregating data
- `numpy` for numerical operations
- `matplotlib` for plotting
- `seaborn` for statistical visualizations and heatmaps
- `plotly` for imported interactive-plot support
- `scikit-learn` for `MinMaxScaler` in the city value-score analysis

Install the dependencies with:

```powershell
python -m pip install pandas numpy matplotlib seaborn plotly scikit-learn
```

## Running the Analysis

The script expects `swiggy.csv` in the current working directory. From the project root, run:

```powershell
Set-Location .\data\Raw
python ..\..\Notebooks\swiggy_restaurant_analysis_main.py
```

On Windows, using the absolute path is also valid:

```powershell
Set-Location "C:\Users\ROG\Downloads\Swiggy-Restaurant-Data-Analysis\data\Raw"
python ..\..\Notebooks\swiggy_restaurant_analysis_main.py
```

The script prints inspection results, summary statistics, ranked tables, and business insights. It also opens many Matplotlib/Seaborn figures. At the end it writes:

- `swiggy_clean.csv`
- `cuisine_analysis.csv`

To run without opening chart windows in a headless environment, set a non-interactive Matplotlib backend before starting Python. The exact command depends on the shell and operating system; for PowerShell:

```powershell
$env:MPLBACKEND = "Agg"
python ..\..\Notebooks\swiggy_restaurant_analysis_main.py
```

With the current relative paths, those generated files will be saved in `data/Raw/`. The already-present project copies are stored in `data/`.

## Deploying the Dashboard

The interactive dashboard is in [`app.py`](app.py), and its deployment dependencies are listed in [`requirements.txt`](requirements.txt). To run it locally:

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud:

1. Push this repository to GitHub.
2. Open [Streamlit Community Cloud](https://streamlit.io/cloud) and sign in with GitHub.
3. Create a new app and select this repository and branch.
4. Set the main file path to `app.py`.
5. Deploy the app.

The dashboard reads `data/swiggy_clean.csv` when it is available and otherwise falls back to `data/Raw/swiggy.csv`. Keep the data files in those repository paths when deploying. Missing cuisine values are normalized to `Unknown`, so changing the cuisine filter does not fail on incomplete source rows.

When code changes are pushed to the `main` branch, Streamlit Community Cloud automatically rebuilds and redeploys the app. If an old error remains visible, use the app's **Manage app** menu to reboot it after confirming that the latest GitHub commit is deployed.

## Analysis Workflow

The script follows this sequence:

1. Imports analysis and visualization libraries and suppresses warnings.
2. Loads `swiggy.csv` with pandas.
3. Inspects shape, columns, data types, descriptive statistics, missing values, and duplicates.
4. Removes exact duplicate rows.
5. Normalizes column names to lowercase and replaces spaces with underscores.
6. Strips leading and trailing whitespace from text columns.
7. Converts `rating` to numeric, treating placeholders such as `--` and `Too Few Ratings` as missing values.
8. Cleans `rating_count` by removing display characters such as `+` and commas and converting the result to numeric.
9. Cleans `cost` by removing the rupee symbol and commas and converting the result to numeric.
10. Validates rating values and summarizes the cleaned dataset.
11. Counts restaurants by city and plots the top 10 cities.
12. Finds the top 15 restaurant names by number of locations as a proxy for chains.
13. Splits comma-separated cuisine values and explodes them into one cuisine per row.
14. Ranks and plots the top 15 cuisines.
15. Plots the distribution of restaurant ratings.
16. Assigns rating categories.
17. Assigns cost categories.
18. Compares city-level average rating and average cost after applying minimum restaurant-count thresholds.
19. Compares cuisines by restaurant count, average rating, and average cost.
20. Plots cost against rating and calculates correlations.
21. Attempts rating-versus-review-count analysis.
22. Identifies highly rated budget restaurants, popular highly rated restaurants, and the most-reviewed restaurants.
23. Calculates city value scores based on rating and cost.
24. Calculates a normalized city value score weighted toward high ratings and lower cost.
25. Plots cuisine rating versus cost and a city-performance heatmap.
26. Exports the cleaned restaurant and exploded-cuisine datasets.
27. Prints a final summary table and three business-oriented insights.

The script labels the sections as numbered steps. The numbering currently skips Step 47 even though the final summary section is labeled Step 48.

## Input Data

Raw file: `data/Raw/swiggy.csv`

The raw dataset contains these fields:

| Column | Description | Cleaning/use |
| --- | --- | --- |
| `id` | Restaurant identifier | Used for distinct restaurant counts |
| `name` | Restaurant name | Used for restaurant ranking and chain proxy analysis |
| `city` | Restaurant city | Used for city-level grouping |
| `rating` | Restaurant rating | Converted to numeric; unavailable ratings become missing |
| `rating_count` | Displayed rating/review count | Symbols and commas are removed before numeric conversion |
| `cost` | Displayed average cost | Rupee symbols and commas are removed before numeric conversion |
| `cuisine` | One or more cuisines, usually comma-separated | Split and exploded for cuisine-level analysis |
| `lic_no` | License number/value from the source | Retained; not validated by the script |
| `link` | Restaurant or menu link | Retained; not validated by the script |
| `address` | Restaurant address | Retained as source text |
| `menu` | Menu path or menu reference | Retained as source text |

The source uses presentation-oriented values such as `--`, `Too Few Ratings`, `50+ ratings`, and `₹ 200`. These values are why cleaning is required before numerical analysis.

## Generated Data

### `swiggy_clean.csv`

Restaurant-level cleaned data. It contains the normalized source columns plus:

- `rating_category`
- `price_category`

### `cuisine_analysis.csv`

Cuisine-level exploded data. A restaurant with multiple cuisines appears once for each cuisine. The exported fields are:

- `id`
- `name`
- `city`
- `cuisine`
- `rating`
- `rating_count`
- `cost`

## Derived Categories and Metrics

### Rating categories

The script groups ratings into these labels:

- `Excellent`
- `Very Good`
- `Good`
- `Average`
- `Below Average`
- `Unknown` for missing ratings

The precise numeric boundaries are defined in the script's `rating_category` function. Keep the script and README together if those thresholds are changed.

### Price categories

Costs are grouped into:

- `Budget`
- `Mid-Range`
- `Premium`
- `Luxury`
- `Unknown` for missing costs

The precise boundaries are defined in the script's `price_category` function.

### City and cuisine comparisons

City and cuisine comparisons require at least 50 restaurants in the relevant group to reduce the effect of very small samples. City value analysis uses a minimum group size of 30.

### Budget and popularity filters

The targeted budget/high-rating analysis uses:

- rating at least `4.5`
- cost at most `500`
- rating count at least `100`

These thresholds are analytical choices, not universal definitions of affordability or popularity.

### City value score

The initial value score is based on rating relative to average cost, scaled as:

```text
value_score = rating / average_cost * 100
```

The script also creates a normalized city score that gives 60% weight to ratings and 40% weight to lower cost. Very low costs, missing values, and small samples can materially affect these rankings.

## Data-Quality Notes and Limitations

- `rating_count` values such as `50+ ratings` may not become numeric with the current cleaning logic because text such as `ratings` remains after symbols are removed. As a result, rating-count analysis, popularity filters, and review-count correlations may be empty or unreliable.
- Missing cuisine values can become the literal text `nan` before cuisine rows are exploded.
- Restaurant-name frequency is only a proxy for chain detection; similarly named independent restaurants may be grouped together.
- Some restaurant counts use rows, while final totals use distinct `id` values. Interpret these measures carefully when duplicates or repeated records exist.
- The source data's license values, URLs, addresses, and menu references are retained but not validated.
- Cost is treated as comparable across restaurants and cities, although the source's cost definition and local pricing context may vary.
- The value score is sensitive to missing data and unusually low costs and should be treated as an exploratory indicator rather than a financial measure.
- Warnings are globally suppressed, which can hide useful conversion or plotting warnings.
- The script displays plots but does not save image files or create an HTML/PDF report.
- Plotly is imported but the current workflow primarily uses Matplotlib and Seaborn.
- One later visualization is labeled as an average-rating-by-city chart but repeats the price-category chart logic; inspect that section before using it for reporting.

## Reproducibility Notes

1. Keep the raw source file unchanged in `data/Raw/`.
2. Run the script from the directory containing the raw CSV, or update the script to use explicit project-relative paths.
3. Use the same dependency versions when comparing results across runs.
4. Treat the generated CSVs as derived artifacts and regenerate them after changing cleaning or categorization logic.
5. Record any changes to thresholds, missing-value handling, or source data before comparing rankings.

## Possible Improvements

- Use explicit paths based on the project root so the script can be run from any directory.
- Parse `rating_count` values such as `50+ ratings` robustly and preserve whether a count is approximate.
- Drop or explicitly label missing cuisine values instead of exporting `nan` as a cuisine.
- Validate that `id` is unique after cleaning and use distinct IDs consistently in group counts.
- Save figures to a dedicated output directory and add a reproducible report.
- Replace global warning suppression with targeted handling of expected conversion warnings.
- Add automated tests for cleaning functions, category boundaries, and value-score calculations.
- Remove unused Plotly imports or add an intentional interactive visualization workflow.

## License and Source Attribution

No license file or formal data license is included in the repository. Add the appropriate license and source attribution before distributing the code or data. Confirm that the source dataset may be redistributed and analyzed under its original terms.
