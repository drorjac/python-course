# L10 - Objects and classes - notebooks

The code matches `Lectures/L10_objects_and_classes.tex`. `L10_01` and `L10_03` are built by
`tools/build_L10_notebooks.py` (edit the builder, not the notebooks). `L10_02` is edited by hand.

| File | Used on slide | What it contains |
|---|---|---|
| `L10_01_class_exercise.ipynb` | Practice in class (Exercises 1-3) | `Plant` (attributes with start values, a method that changes two of them), `Cart` with a dict of items and 18% VAT, `Book` + `Library` (a list of objects, going further); hints in collapsible cells; answers locked (password given in class) |
| `L10_class_exercises.ipynb` | Class work: the triangle | Given `Point` and `Triangle` (`sides()`); add `is_right()` (Pythagoras), `area()` (formula given), `contains(p)` (three small triangles); a check cell after each; answers locked (password given in class). Built by `tools/build_L10_class_notebook.py` |
| `L10_02_objects_and_classes.ipynb` | Every value is an object ... Bug Zoo: a typo makes a new attribute; Try it! | `type()`, methods you know, dict → `class Student`, `Point` with `__init__`/`self`, two separate objects, Predict (`p`, `q`), `distance_to`, `add_grade`/`average`, `__str__`, `Culture`, `BankAccount`, the cat joke, Predict two dishes, a list of objects, `Cart` holding a list, attribute vs method (`move`), Bug Zoo (forgotten `self` x2, `Point` vs `Point()`, typo attribute); Your turn 1-4 with solutions |
| `L10_03_self_exercise.ipynb` | - (at home) | 5 exercises with solutions: `Dog.bark`, `Counter`, `Bottle` (no negative amount), `Playlist` with `__str__`, a list of `Student` objects from a dict |

Moved here on 2026-12-03 (12-lecture plan): `L10_02` was `L11/L09_00_objects_and_classes.ipynb`.
