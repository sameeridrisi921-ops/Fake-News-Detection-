# TruthLens — Fake News Detection System (Project Report Template)
**Theme:** Navy Blue, White, Steel Silver + Rusty Orange Buttons
**Tech:** Flask, SQLite, TF-IDF, Logistic Regression, RSS Ingestion, Dashboard Analytics
**Group Members:** ________________________________
**Guide/Teacher:** ________________________________
**College/Department:** ________________________________
**Academic Year:** ________________________________

---

## 1. Abstract
- TruthLens is a web-based fake news detection system that classifies a given news text into **Real**, **Fake**, or **Uncertain**.
- The solution uses classical machine learning with TF-IDF features and Logistic Regression, along with confidence-based safety rules.
- The application provides a clean multi-page UI, prediction history, user feedback, a live RSS feed, and an analytics dashboard.

## 2. Introduction
- Fake news is misinformation presented as legitimate news with the intention to mislead.
- Rapid sharing on social media increases the impact of false information and reduces verification time.
- Automated detection helps users quickly estimate credibility, but final verification must be done by humans.

## 3. Problem Statement
- Users often receive news through unverified sources and forward it without checking authenticity.
- Manual verification is time-consuming and not always possible in urgent situations.
- There is a need for a system that can estimate authenticity and clearly show uncertainty when evidence is weak.

## 4. Objectives
- Build a web application to classify text as Real/Fake/Uncertain.
- Show confidence score and prevent over-confident output using a risk/uncertainty policy.
- Store predictions and feedback in a database for analytics.
- Provide an attractive UI theme and multiple pages suitable for college demo.

## 5. Scope
- This project focuses on text-based detection for short claims and long articles.
- It supports local deployment using Flask and SQLite for easy setup.
- The system is extensible to larger datasets and improved ML models in future work.

## 6. Literature Survey (Short)
- Text classification approaches include bag-of-words, TF-IDF, and deep learning embeddings.
- Baseline models (LogReg, SVM, Naive Bayes) are strong for many NLP tasks and fast to deploy.
- Modern models (Transformers) can improve accuracy but require more compute and careful deployment.

## 7. Proposed System
- User pastes text in Detect page → preprocessing → model inference → confidence calculation → risk guard → final label.
- If confidence is low, the system downgrades to Uncertain to reduce wrong certainty.
- Prediction is saved into SQLite and shown in dashboard analytics.

## 8. System Architecture
- Frontend: Jinja2 templates + CSS theme + JS charts.
- Backend: Flask routes for pages, API, auth, feedback, and predictions.
- Database: SQLite tables for users, predictions, feedback, RSS items, and audit logs.
- ML: Two pipelines for Claim model and Article model.

## 9. Modules
- Authentication Module: Register/Login/Logout with hashed passwords.
- Detection Module: Text input, preprocessing, prediction, confidence display.
- Risk Guard Module: Uncertainty policy for low confidence predictions.
- Live Feed Module: RSS ingestion of latest news titles.
- Dashboard Module: Charts for label distribution and model usage.
- Feedback Module: User feedback stored for future retraining.

## 10. Dataset
- A small sample dataset is included for offline demo.
- For real-world training, open datasets can be plugged through builder scripts (LIAR/WELFake style).
- Dataset columns: text, label where label ∈ {real, fake}.

## 11. Preprocessing
- Lowercasing, URL removal, punctuation cleanup, whitespace normalization.
- Stopword filtering for common function words.
- Feature extraction using TF-IDF with uni-grams and bi-grams.

## 12. ML Model
- Logistic Regression is used as the classifier due to simplicity and probabilistic output.
- Probability is converted to confidence percentage.
- Confidence thresholds are applied to decide final label and risk flag.

## 13. Evaluation
- Accuracy, precision, recall, and F1-score can be printed after training.
- The project also displays per-user analytics in dashboard.
- Uncertain label is used to reduce harmful confident mistakes.

## 14. Results (Screenshots)
- Add screenshots of: Home, Detect, Result, Dashboard, Live Feed, Login/Register.
- Paste screenshots below (or attach in appendix).

## 15. Conclusion
- TruthLens demonstrates an end-to-end ML product workflow: data → model → web app → analytics.
- The confidence + uncertainty rule increases trustworthiness in real usage.
- Future work includes larger datasets, advanced NLP models, and better calibration.

## 16. Future Scope
- Add transformer-based embeddings for improved accuracy.
- Add claim-source verification and URL credibility scoring.
- Add multilingual detection (Hindi/English/Urdu).
- Deploy on cloud with CI/CD and a proper database server.

## 17. References
- Add dataset and research paper references here (LIAR, WELFake, fact-checking sources, etc.).

## Appendix A — Detailed Viva Points

1. Define Fake News and why it spreads fast.
2. Explain TF-IDF in simple terms with an example.
3. Explain Logistic Regression and probability output.
4. What is confidence score? Why not always trust it?
5. Why Uncertain label is needed in real-world systems?
6. Difference between Claim model and Article model.
7. What does SQLite store in this project?
8. How Live RSS ingestion works?
9. How user feedback can be used for retraining?
10. What are limitations of the current model?

## Appendix B — Screenshot Placeholders

### Screenshot 1
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 2
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 3
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 4
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 5
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 6
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 7
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 8
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 9
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 10
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 11
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 12
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 13
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 14
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 15
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 16
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 17
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 18
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 19
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 20
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 21
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 22
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 23
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 24
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 25
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 26
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 27
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 28
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 29
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

### Screenshot 30
**Title:** ________________________________
**Description:** ___________________________
**Image:** (paste here)

## Appendix C — Project Work Log (Fill for Evaluation)

### Day 1
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 2
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 3
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 4
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 5
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 6
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 7
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 8
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 9
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 10
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 11
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 12
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 13
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 14
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 15
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 16
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 17
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 18
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 19
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 20
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 21
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 22
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 23
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 24
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 25
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 26
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 27
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 28
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 29
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 30
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 31
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 32
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 33
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 34
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 35
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 36
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 37
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 38
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 39
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 40
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 41
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 42
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 43
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 44
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 45
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 46
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 47
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 48
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 49
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 50
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 51
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 52
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 53
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 54
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 55
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 56
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 57
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 58
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 59
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

### Day 60
- Task Done: ________________________________
- Issues Faced: _____________________________
- Solution/Notes: ___________________________
- Next Plan: ________________________________

