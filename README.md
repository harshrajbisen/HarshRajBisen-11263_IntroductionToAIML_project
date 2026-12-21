# 🤖 Introduction to AI & ML — Practicals (30 Experiments)

| 📌 Field | 📝 Value |
|---|---|
| 👤 **Name** | Harsh Raj Bisen |
| 🆔 **Roll Number / ERP** | 11263 |
| 🏫 **Section** | 3F |

Experiments **1–11 are written in Prolog** (your own files, unchanged). Experiments 16, 19, 20 and 22 are your own Python files, also unchanged. The remaining experiments are new Python programs, each saving an `*_output.txt` file (plus CSV / PNG files where useful) in its own unit folder.


## 📘 Unit 1: Introduction to AI and Intelligent Agents

| Exp | Title | File | Source | Output file(s) |
|---|---|---|---|---|
| 1 | Knowledge Base: Student-Course database | `Unit_1/Experiment-01_p.pl` | Yours (kept as-is) | - |
| 2 | Arithmetic, Factorial, Fibonacci (recursion) | `Unit_1/EXP-02Factorial.pl` | Yours (kept as-is) | - |
| 3 | List operations: append, reverse, member | `Unit_1/Experiment-03_pi.pl` | Yours (kept as-is) | - |
| 4 | Timetable database | `Unit_1/Exp-4_TimeTable_pi.pl` | Yours (kept as-is) | - |
| 5 | Student performance rules | `Unit_1/Exp-5_StudentPerformanceDataBase_pi.pl` | Yours (kept as-is) | - |
| 6 | Route / direct connection (BFS in Python also added) | `Unit_1/Experiment_06DirectConnection_pi.pl + Unit_1/exp06_bfs_shortest_path.py` | Yours (kept as-is) + extra BFS | exp06_bfs_output.txt |

## 📘 Unit 2: Problem Solving and Searching

| Exp | Title | File | Source | Output file(s) |
|---|---|---|---|---|
| 7 | Greedy Best-First Search | `Unit_2/EX-7_BFS_pi.pl` | Yours (kept as-is) | - |
| 8 | A* Search | `Unit_2/Exp-8_AstarSearch_pi.pl` | Yours (kept as-is) | - |
| 9 | Hill Climbing | `Unit_2/EX-09_Hill_Climbing_pi.pl` | Yours (kept as-is) | - |
| 10 | Simulated Annealing | `Unit_2/EXP-10Simulations_Analen.pl` | Yours (kept as-is) | - |
| 11 | Map-Coloring CSP | `Unit_2/EX-11_ColorMap.pl` | Yours (kept as-is) | - |
| 12 | N-Queens using backtracking | `Unit_2/exp12_n_queens.py` | New (Python) | exp12_n_queens_output.txt |

## 📘 Unit 3: Knowledge Representation and Reasoning

| Exp | Title | File | Source | Output file(s) |
|---|---|---|---|---|
| 13 | Blocks World (on, clear, on_table) + planner | `Unit_3/exp13_blocks_world.py` | New (Python) | exp13_blocks_world_output.txt |
| 14 | University Course Advisory system | `Unit_3/exp14_course_advisory.py` | New (Python) | exp14_course_advisory_output.txt |
| 15 | Resolution and Unification (FOL) | `Unit_3/exp15_resolution_unification.py` | New (Python) | exp15_resolution_output.txt |
| 16 | Semantic Network | `Unit_3/11674_exp16.py` | Yours (kept as-is) | 11674_exp16_output.txt |
| 17 | Legal Eligibility Checker | `Unit_3/exp17_legal_eligibility.py` | New (Python) | exp17_legal_eligibility_output.txt |
| 18 | Expert System: car fault diagnosis | `Unit_3/exp18_expert_system_car_fault.py` | New (Python) | exp18_expert_system_output.txt |

## 📘 Unit 4: Reasoning Under Uncertainty and Game Playing

| Exp | Title | File | Source | Output file(s) |
|---|---|---|---|---|
| 19 | Bayes' Theorem | `Unit_4/Experiment_19.py` | Yours (kept as-is) | Experiment_19_output.txt |
| 20 | Bayesian Network (Burglary-Alarm) | `Unit_4/11674_exp20.py` | Yours (kept as-is) | 11674_exp20_output.txt |
| 21 | Confidence factors / probability weights | `Unit_4/exp21_confidence_factors.py` | New (Python) | exp21_confidence_factors_output.txt, exp21_confidence_chart.png |
| 22 | Weather prediction (humidity, temperature) | `Unit_4/Experiment22.py` | Yours (kept as-is) | Experiment22_output.txt |
| 23 | Tic-Tac-Toe with Min-Max | `Unit_4/exp23_tictactoe_minimax.py` | New (Python) | exp23_tictactoe_output.txt |
| 24 | Alpha-Beta Pruning vs Min-Max | `Unit_4/exp24_alpha_beta_pruning.py` | New (Python) | exp24_alpha_beta_output.txt |

## 📘 Unit 5: Fundamentals of Machine Learning and AI Ethics

| Exp | Title | File | Source | Output file(s) |
|---|---|---|---|---|
| 25 | Naive Bayes classifier | `Unit_5/exp25_naive_bayes.py` | New (Python) | exp25_naive_bayes_output.txt |
| 26 | Min-Max scaling and Standardization | `Unit_5/exp26_scaling.py` | New (Python) | exp26_scaling_output.txt, 2 CSVs, 1 PNG |
| 27 | Exam performance prediction | `Unit_5/exp27_exam_prediction.py` | New (Python) | exp27_exam_prediction_output.txt, 2 CSVs |
| 28 | Bias-Variance tradeoff | `Unit_5/exp28_bias_variance.py` | New (Python) | exp28_bias_variance_output.txt, PNG |
| 29 | Accuracy from a confusion matrix | `Unit_5/exp29_confusion_matrix.py` | New (Python) | exp29_confusion_matrix_output.txt, PNG |
| 30 | Loan approval: k-NN and rule-based, precision/recall/F1 | `Unit_5/exp30_loan_approval.py` | New (Python) | exp30_loan_approval_output.txt, 2 CSVs |

## ▶️ How to Run

Python 3.9+ is required for the Python programs.

```bash
pip install -r requirements.txt
python Unit_3/exp15_resolution_unification.py
python Unit_5/exp30_loan_approval.py
```

Prolog files (`.pl`) are run in SWI-Prolog / Visual Prolog as before, e.g. `swipl Unit_2/Exp-8_AstarSearch_pi.pl`, then enter the query written in the comment at the end of each file.

## 🗂️ Folder Structure

```
Intro-to-AIML-Practicals-Harsh Raj Bisen-11263/
├── README.md
├── requirements.txt
├── Unit_1/  (Exp 1-6)
├── Unit_2/  (Exp 7-12)
├── Unit_3/  (Exp 13-18)
├── Unit_4/  (Exp 19-24)
└── Unit_5/  (Exp 25-30)
```
