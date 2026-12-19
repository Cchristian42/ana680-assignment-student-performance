[README.md](https://github.com/user-attachments/files/36591864/README.md)
# ana680-assignment-student-performance# ANA 680 Week 2 - Student Performance Flask App

A Flask web app that predicts a student's **race/ethnicity group (A to E)** from their math, reading and writing scores, using the Kaggle "Students Performance in Exams" dataset. The model is a Random Forest classifier, and the app is deployed to Render through a GitHub Actions CI/CD pipeline.

- **Live app:** https://ana680-assignment-student-performance.onrender.com
  (Render free tier: the first load after a quiet period can take about 50 seconds while the app wakes up.)
- **Repository:** https://github.com/Cchristian42/ana680-assignment-student-performance

## How it works

1. `train_model.py` loads `data/StudentsPerformance.csv`, uses `math score`, `reading score` and `writing score` as the features and `race/ethnicity` as the target, and makes a stratified 80/20 train/test split.
2. It trains `RandomForestClassifier(n_estimators=200, max_depth=5, random_state=42)` and saves it as `model.pkl`. Test accuracy is **0.3450**.
3. `app.py` loads `model.pkl` and serves two routes:
   - `/` shows a form for the three scores (0 to 100)
   - `/predict` runs the model and shows "Predicted race/ethnicity: group X"

### About the accuracy

With five groups, random guessing gives about 20%, and always guessing the largest group (C, 31.9% of students) gives about 32%. The model's 34.5% is only a little better than that, which shows that test scores carry very little information about a student's race/ethnicity group. The goal of the assignment is the deployment pipeline, not a high accuracy.

## Project structure

```
.
├── .github/workflows/deploy.yml   # CI/CD: test job, then deploy job
├── data/StudentsPerformance.csv   # Kaggle dataset
├── templates/index.html           # input form and result
├── app.py                         # Flask app
├── train_model.py                 # trains and pickles the model
├── model.pkl                      # trained Random Forest
├── test_app.py                    # automated tests run in CI
├── requirements.txt               # Python packages
├── Procfile                       # web: gunicorn app:app
└── .python-version                # 3.11
```

## Run it locally (Windows)

```powershell
git clone https://github.com/Cchristian42/ana680-assignment-student-performance.git
cd ana680-assignment-student-performance
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. For example, math 70, reading 80, writing 75 predicts **group C**.

On macOS or Linux, activate the environment with `source venv/bin/activate` instead.

To retrain the model: `python train_model.py` (this overwrites `model.pkl`).

To run the tests: `python test_app.py`

## CI/CD pipeline

The workflow `.github/workflows/deploy.yml` runs on every push to `main`:

1. **test (CI):** sets up Python 3.11, installs `requirements.txt` and runs `test_app.py`, which checks that the home page loads and that a prediction returns a group.
2. **deploy (CD):** runs only if `test` passes (`needs: test`). It calls the Render deploy hook, which tells Render to pull the latest code and redeploy.

The deploy hook URL is stored as the repository secret `RENDER_DEPLOY_HOOK`, so it never appears in the code. Render's own auto-deploy is turned off, so a release only happens after the tests pass.

## Deployment platform

The assignment was written for Heroku. Per Dr. Smith's December 14 announcement allowing Render or another comparable platform, this app is deployed on Render's free tier. The CI/CD requirement is met with GitHub Actions as described above.
