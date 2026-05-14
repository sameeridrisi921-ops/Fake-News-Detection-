TRUTHLENS_PROJECT (Navy/White/Steel + Rusty Orange UI)
========================================================

RUN IN VS CODE (Windows)
-----------------------
1) Open this folder in VS Code
2) Create venv:
   python -m venv .venv
3) Activate:
   .venv\Scripts\activate
4) Install:
   pip install -r requirements.txt
5) Start server:
   python -m TruthLens.app
6) Open:
   http://127.0.0.1:5000

IMPORTANT NOTES
---------------
A) Datasets
   - Small sample datasets are included in:
       TruthLens/data/claim_dataset.csv
       TruthLens/data/article_dataset.csv
   - For real-world large training, use:
       TruthLens/ml/build_liar.py
       TruthLens/ml/build_welfake.py
     (These scripts download/open-source mirrors or guide you to place files in data/raw/)

B) Models / Artifacts
   - If artifacts are missing, app runs in DEMO mode (returns UNCERTAIN more often).
   - To train and generate artifacts:
       python -m TruthLens.ml.train_article
       python -m TruthLens.ml.train_claim

C) DB
   - SQLite DB is at TruthLens/db/truthlens.db
   - App stores Users, Predictions, Feedback, Live RSS titles.

PROJECT PAGES
-------------
/                 Home (hero.jpg)
/detect           Detection form
/result           Result page
/dashboard        Analytics (charts)
/feed             Live RSS feed
/about            About
/learn            ML basics
/learn-more       Verification guide
/faq              FAQ
/terms            Terms
/privacy          Privacy
/admin            Admin status

Enjoy ✅
