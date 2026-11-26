# NWERC 2025 Local Simulation Environment

This environment provides a 1:1 replica of the official **ICPC NWERC 2025** judging system (DOMjudge / Kattis) directly on your local machine.

---

## 🚀 Quick Start

From PowerShell / Terminal in this directory:

### 1. Test your solution against sample cases (Fast development loop)
```powershell
python nwerc.py test A
# Or if using the batch shortcut:
.\nwerc test A
```
*(By default, looks for `solutions/A.py` or `solutions/A.cpp`. You can also specify an explicit path: `python nwerc.py test A path/to/script.py`)*

### 2. Submit to the full Judge suite (Samples + Secret Test Cases)
```powershell
python nwerc.py submit A
```
* Runs your script against **all official secret test cases** under the exact contest time limits.
* Evaluates using official output validators (checkers), precision rules, and multi-solution verifiers.
* On acceptance (`AC`), awards the official balloon and updates your Scoreboard!

### 3. Start a new problem solution with fast I/O template
```powershell
python nwerc.py new C py     # Creates solutions/C.py
python nwerc.py new C cpp    # Creates solutions/C.cpp
```

### 4. Check Problem Set & Scoreboard
```powershell
python nwerc.py status       # List all 12 problems, time limits, and solve status
python nwerc.py scoreboard   # Terminal scoreboard with rank, attempts, and penalties
python nwerc.py web          # Opens the interactive DOMjudge-styled web scoreboard
```

---

## 📋 Problem Set Overview

| Letter | Problem Name | Time Limit | Balloon Color | Checker / Notes |
| :---: | :--- | :---: | :---: | :--- |
| **A** | Arcade Crane | 2.0s | `#a3b48d` (Olive Green) | Custom Validator (moves $\le 5000$) |
| **B** | Bisecting Bargain | 2.0s | `#a1cdeb` (Light Blue) | Custom Validator (currency subsets) |
| **C** | Canal Crossing | 4.0s | `#f8db46` (Yellow) | Standard Diff (shortest tour) |
| **D** | Dreamcatcher | 1.0s | `#edc0d2` (Pink) | Custom Validator (geometry) |
| **E** | Erratic Lights | 2.0s | `#7cbb5a` (Green) | Float Validator ($10^{-6}$ precision) |
| **F** | Fair Share | 3.0s | `#4f575c` (Slate Gray) | Custom Validator (any valid person) |
| **G** | Group Photo | 4.0s | `#e99c34` (Orange) | Standard Diff |
| **H** | Hasty Haul | 3.0s | `#008f4c` (Emerald Green)| Multi-Pass Interactor |
| **I** | Illuminated Stalls | 8.0s | `#59317c` (Deep Purple) | String Diff (`yes` / `no`) |
| **J** | Juggling Keys | 5.0s | `#00ade6` (Cyan) | Custom Validator (0/1 key string) |
| **K** | KIT Finding | 2.0s | `#ca3639` (Red) | Custom Validator (word search grid) |
| **L** | Last Christmas | 1.0s | `#a487ba` (Lavender) | String Diff (artist name or `tie`) |

---

## 📂 Directory Layout

```
NWERC/
├── nwerc.py             <- Core CLI judge runner
├── nwerc.bat            <- Quick runner wrapper (.\nwerc ...)
├── scoreboard.json      <- Persistent submission & penalty database
├── scoreboard.html      <- Interactive DOMjudge web scoreboard
├── contest.en.pdf       <- Official contest problem set PDF
├── solutions.pdf        <- Official jury solution slides and analysis
├── problem-slides.en.pdf<- Official presentation slides
├── templates/           <- Fast I/O skeletons (template.py, template.cpp)
├── solutions/           <- Your workspace for writing scripts (A.py, B.py, etc.)
└── problems/            <- Full problem packages
    ├── A/               <- Arcade Crane
    │   ├── data/sample/ <- Sample test cases (.in, .ans)
    │   ├── data/secret/ <- Official secret judge cases (.in, .ans)
    │   ├── validator.exe<- Official compiled C++ output validator
    │   └── submissions/ <- Jury accepted reference solutions
    ├── B/ ...
    └── L/ ...
```

---

## 💡 Contest Tips & Reference Solutions
- Every problem folder in `problems/<letter>/submissions/accepted/` includes official jury accepted solutions in Python, C++, and Java. If you get stuck or want to benchmark performance, you can inspect how the jury solved it.
- Official explanations, mathematical proofs, and asymptotic complexities are available in [solutions.pdf](file:///C:/Users/kimpe/Documents/DTU Vault/7th Semester/NWERC/solutions.pdf).
