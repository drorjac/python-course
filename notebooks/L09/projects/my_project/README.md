# Lecture 9 at home, step 2: my project

Simple code from Lectures 7-9, split into files, plus a notebook that uses them.

1. Done `first_project`? Good. This folder is in the same download, `L09_projects.zip`.
2. This time, start a new project and copy the files in:
   - PyCharm: File > New Project, name it after you (e.g. `dana_project`),
     untick "Create a welcome script". Then drag all the files of `my_project`
     (the files, not the folder) into the project panel.
   - VS Code: make an empty folder (e.g. `dana_project`), File > Open Folder,
     then drag all the files of `my_project` into the Explorer panel.
3. Choose the Python to use (the first time only):
   - PyCharm made an environment with the new project: nothing to do.
   - VS Code: Ctrl+Shift+P (Mac: Cmd+Shift+P), then "Python: Select Interpreter".
4. Run `main.py`. It works if it prints `85.0` and `7`.
5. Open `use_my_functions.ipynb` and run the cells from the top. VS Code needs the
   Jupyter extension. If the IDE asks to install Jupyter or `ipykernel`, say yes
   (or type `pip install ipykernel` in the IDE's Terminal).

| File | Lecture | What is inside |
|---|---|---|
| `functions.py` | 7 | `with_tip`, `pizza_share`, `celsius_to_fahrenheit`, `average`, `spread` |
| `dictionaries.py` | 8 | `count_words`, `most_common`, `count_vowels`, `low_high` |
| `safe.py` | 9 | `to_int`, `safe_average`, `price_or_zero`, `ask_whole_number` (try / except) |
| `bugs.py` | 9 | three functions with a logic bug: find them with the debugger |
| `grades.py` | 5-9 | a small grade book that imports `functions.py` and `safe.py` |
| `main.py` | | a short program: `import functions` |
| `use_my_functions.ipynb` | | a notebook that imports every file |

All files must stay in the **same folder**, or `import` will not find them.

Changed a `.py` file while the notebook is open? Restart the notebook's kernel,
then run the cells again: a notebook imports a file only once.
