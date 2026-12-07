# Project 5: Student Result Predictor 🔴 (your first full ML project)

## The task
Using `datasets/students.csv`, build a model that predicts a student's **final score**
from their study hours, attendance, previous score and city — then let a user type
in new student details and get a prediction.

## Requirements
1. **Load & explore** – shape, missing values, duplicates, basic statistics.
2. **Clean** – remove duplicates. (Leave missing values for the pipeline to handle.)
3. **Visualise** – at least one chart (e.g. study hours vs final score) saved as PNG.
4. **Prepare** – features `X` = study_hours, attendance, previous_score, city; target `y` = final_score.
   Split 80/20.
5. **Pipeline** – impute → scale numbers, impute → one-hot encode city → model.
6. **Compare** at least 2 models (e.g. `LinearRegression`, `RandomForestRegressor`) using MAE and R².
7. **Save** the best pipeline with `joblib`.
8. **Predict** – a function `predict_score(hours, attendance, previous, city)` that loads the model and returns a score.

## Bonus ⭐
- Use `cross_val_score` instead of a single split (the dataset is small!).
- Turn it into a classifier that predicts pass/fail instead.
- Write down 3 ideas to make the model better (more data? new features?).

## Concepts practised
pandas · matplotlib · scikit-learn pipelines · evaluation metrics · joblib · functions

## AI connection
This is the full ML workflow. In a real job, the next step is wrapping `predict_score` in a web API.
