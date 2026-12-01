# Run the Project on Windows

1. In File Explorer, right-click the downloaded ZIP and choose **Extract All**. Open the extracted `EM_Project_CardiacAblation` folder. You should see `check.py`, `requirements.txt`, `emlab`, `scripts`, and `tests`.
2. Install standard 64-bit Python 3.15 from [Python.org](https://www.python.org/downloads/) and select **Add Python to PATH** when the installer offers that option. In a new PowerShell window, run `py -3.15 --version`. If only `python --version` works and reports Python 3.15, substitute `python` for `py -3.15` in the environment creation command.
3. In File Explorer, click the project folder’s address bar, type `powershell`, and press Enter. This opens a terminal in the project folder.
4. Create a fresh environment in the extracted project and run these commands one line at a time. If you already have a `.venv` created with an older Python, use `.venv315` in place of `.venv` in every command below. The commands use the environment’s Python directly.

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe check.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/m0_warmup.py
.\.venv\Scripts\python.exe scripts/m1_navigation_field.py
.\.venv\Scripts\python.exe scripts/m2_steering.py
.\.venv\Scripts\python.exe scripts/m3_coil_budget.py
.\.venv\Scripts\python.exe scripts/m4_tissue.py
.\.venv\Scripts\python.exe scripts/m5_system.py
.\.venv\Scripts\python.exe scripts/design_studies.py
```

5. Confirm that the version line says **Python 3.15.x** and pytest shows **29 passed**, then open the updated PNG files in `figures` and CSV files in `results`. The last command runs the supplemental mesh studies and can take several minutes. For a recording, run the full workflow once in advance and show the early part of the longer commands live or trim the waiting time.
6. If Python reports that it cannot open `check.py`, use `Get-Location` and `Get-ChildItem` to verify that the terminal is in the folder containing the file. If a dependency is missing, rerun the install line with the same virtual-environment Python. If your terminal replaces special characters, run `$env:PYTHONIOENCODING = "utf-8"` and use Windows Terminal. Keep `EMLAB_IMPL` unset so the tests use your local `emlab` code.

The [Python 3.15 transcript](../results/verification_python315.txt) records the Linux execution and Windows x64 wheel download check. Use the commands above to verify execution on your Windows computer.
