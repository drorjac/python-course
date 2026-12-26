# L11 - NumPy & pandas - notebooks

The code matches the lecture slides (rebuilt on 2026-12-24).

| File | Used on slide | What it contains |
|---|---|---|
| `L11_00_import.ipynb` | Why use a package? ... A package: the same syntax | write `cafe.py` and import it, four ways to write `import`, the same with NumPy, `ModuleNotFoundError`; one exercise with a solution |
| `L11_02_numpy_basics.ipynb` | import, then make an array ... Predict the output (NumPy part) | `np.array` of coffee prices, list `* 2` vs array `* 2`, VAT in one line, `prices[prices > 12]`, `np.mean/median/percentile/max`, a 3x4 grades table: `shape`, `grades[1, 2]`, `mean(axis=0/1)`, attribute vs method; exercises with solutions |
| `L11_03_pictures.ipynb` | A tiny picture is a small table ... Extra: photo filters | a 5x5 heart drawn with `plt.imshow`, `cat.png` read with Pillow, gray `(300, 451)` vs color `(300, 451, 3)`, pixel numbers, the three color layers, quality with `cat[::10, ::10]`; extra: filters (`255 - cat`, crop, flip, `cat // 2`, `gray > 100`), your own photo; exercises with solutions |
| `L11_04_coffee_pandas.ipynb` | A DataFrame ... Every number column, in one loop | `pd.DataFrame` from a dictionary, `read_csv`, `head()`, one column, filter rows, `value_counts()`, `describe()`, `to_numpy()`, a new column, `select_dtypes("number")` in a loop (as in HW3 Part C); exercises with solutions |
| `L11_05_bug_zoo.ipynb` | Bug Zoo: names must be exact | forgotten import, `list * 1.18`, a wrong file name, a wrong column name, each with its fix |
| `L11_class_exercises.ipynb` | See the table, Do two things go together?, Class work: ask the penguins | a real CSV file from start to end: read, look, `dropna()`, a bar plot and a scatter plot, then 7 exercises with pandas and NumPy (counts, statistics, grams to kg, mean per species in a dictionary, the table as a 2-D array, the mystery penguin, a scatter plot with a color for each species); a check cell after each; answers locked (password given in class) |
| `L11_07_extras.ipynb` | The slides marked GOING FURTHER, at the end | **optional**: Biopython, SymPy, Astropy, NetworkX; `arange`, slices, `argmax`, random dice, `reshape`; crop, the 255 trap, blur, edges, swapped colors; two conditions, `iloc` / `loc`, missing values, `merge` and `to_csv` |
| `L11_01_tables_and_median.ipynb` | Extra: the median by hand | **optional, at home**: lists of lists, nested loops, a matrix, CSV lines with `split(",")`, `median()` and `quantile()` by hand |
| `L11_06_self_exercise.ipynb` | - (at home) | menu prices as an array with a discount, a tiny class roster as a DataFrame; solutions at the end |

## Data

| File | What it is |
|---|---|
| `data/penguins.csv` | Real data: 344 penguins, Palmer Station, Antarctica, 2007-2009, with missing values. palmerpenguins (Horst, Hill, Gorman), CC0. For the class work. |
| `data/coffee_orders.csv` | Made-up toy data for this course: 40 orders at a campus café (Sun-Thu), columns `day, drink, size, price, rating`. |
| `data/cat.png` | Chelsea the cat, the sample photo of scikit-image, CC0. |
