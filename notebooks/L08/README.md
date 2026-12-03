# L08 - Dictionaries - notebooks

Built by `tools/build_L08_notebooks.py` (edit the builder, not the notebooks). The code matches
`Lectures/L08_dictionaries.tex`.

| File | Used on slide | What it contains |
|---|---|---|
| `L08_01_dictionaries.ipynb` | With lists only, it hurts; Create, look up, change; Remove and count; One key, one value; Is it there?; Bug Zoo: the missing key; What can be a key?; Try it!; Predict the output (`stock`) | parallel lists going out of step, menu dict (add, update), `del`, `pop`, `len`, duplicate keys, `in` / `get(key, backup)`, KeyError and its fixes, keys vs values (list key TypeError); exercises: songs dict, add/change/delete, `get` with a backup, order total |
| `L08_02_dict_recipes.ipynb` | A for loop walks over the keys; items(); Recipes 1-7; From text to words: split(); Dictionaries and functions; Try it!; Predict the output (`banana`) | total/average, best name, filter, tally with if/else and with `get`, `split()`, receipt with 18% VAT, Sorting Hat grouping, caller ID (inverse dict), `count_words` / `most_common`; exercises: count words, most common word, group friends by city |
| `L08_03_nested_and_tuples.ipynb` | A value can be a list; A dictionary inside a dictionary; A list of dictionaries; Real data looks like this; Tuples 1-3; Which collection when?; Predict the output (`team`) | gradebook (dict of lists), student records (dict of dicts), orders table (list of dicts), JSON weather, tuple basics + TypeError, unpacking, returning two values, `.items()` as tuples, tic-tac-toe board with tuple keys; exercises: gradebook, latte total, `first_last` |
| `L08_04_bug_zoo.ipynb` | Bug Zoo slides | 7 bugs, each with a fix: missing key, `+= 1` on a new key, list as a key, loop without `.items()`, `in` checks keys, deleting while looping, changing a tuple |
| `L08_05_self_exercise.ipynb` | - (at home) | 7 exercises with solutions: menu total, word count, pass/fail, vowel counter (function returns a dict), grouping `(item, category)` tuples, class averages (nested), `min_max` returning a tuple |
| `L08_06_class_exercise.ipynb` | Practice in class (Exercises 1-5) | word counter top 3, gradebook, shop and cart with VAT, tiny search engine (inverted index), leaderboard (going further); hints in collapsible cells; **answers locked, password = `L08`** |

Moved out on 2026-12-03 (12-lecture plan): tables and median -> L11, debugging and try/except -> L09,
prompting -> L09. They wait in `code/lectures/_moved_from_L08/`.
