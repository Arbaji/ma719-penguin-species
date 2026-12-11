# Can one number identify a penguin's species?

MA719 Programming for Data Scientists: final project.

A small data analysis in Python asking whether a single measurement, the ratio of a penguin's bill length to its bill depth, is enough to tell the three Palmer penguin species apart.

## Question

Can the ratio of bill length to bill depth, on its own, tell which species a penguin is (Adelie, Chinstrap or Gentoo), and how often is it right?

## How the rule works

Each penguin's bill length is divided by its bill depth, and that one number decides the guess:

| Bill length ÷ bill depth | Guessed species |
|---|---|
| below 2.39 | Adelie |
| 2.39 up to 2.91 | Chinstrap |
| 2.91 or more | Gentoo |

Each cut-off sits halfway between the average ratios of the two neighbouring species (Adelie 2.12, Chinstrap 2.65, Gentoo 3.18). A ratio exactly on a cut-off goes to the higher group.

## Main finding

Yes, mostly. Using two cut-offs (ratio below 2.39 → Adelie, 2.39 up to 2.91 → Chinstrap, 2.91 or more → Gentoo), the ratio identifies the species correctly for **95.6% of penguins (327 of 342)**. Every mistake is between neighbouring species: no Adelie is ever mistaken for a Gentoo.

![Bill ratio by species](bill_ratio_by_species.png)

## Files

| File | What it is |
|---|---|
| `penguin_species.ipynb` | The analysis notebook: loading and checking the data, handling missing values, the analysis, the chart and the answer |
| `penguin_tools.py` | My three functions (`bill_ratio`, `classify_species`, `accuracy_percent`), each with a docstring. Created by a `%%writefile` cell in the notebook |
| `test_penguin_tools.py` | 12 pytest tests for those functions, including boundary cases (a ratio exactly on a cut-off) and edge cases (empty or mismatched lists). Created by a `%%writefile` cell in the notebook |
| `penguins.csv` | The data (344 penguins) |
| `bill_ratio_by_species.png` | The chart, saved by the notebook |

## Data

**Palmer Penguins.** The data are measurements of 344 Adelie, Chinstrap and Gentoo penguins from three islands near Palmer Station, Antarctica, collected between 2007 and 2009 by Dr Kristen Gorman and the Palmer Station Long Term Ecological Research Program.

- Source file: <https://github.com/allisonhorst/palmerpenguins> (`inst/extdata/penguins.csv`), saved here unchanged as `penguins.csv`.
- Licence: CC0 (public domain).
- Gorman, K. B., Williams, T. D. & Fraser, W. R. (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus *Pygoscelis*). *PLoS ONE* 9(3), e90081.
- Horst, A. M., Hill, A. P. & Gorman, K. B. (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. R package version 0.1.0.

## How to run

Open `penguin_species.ipynb` in Google Colab or Jupyter and choose **Restart & Run All**. The notebook writes `penguin_tools.py` and `test_penguin_tools.py`, runs the tests, and then runs the analysis. It needs `pandas`, `matplotlib` and `pytest`, all of which come with Colab.

To run the tests on their own: `python -m pytest -v test_penguin_tools.py`

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Arbaji/ma719-penguin-species/blob/main/penguin_species.ipynb)
