# AI workflows

(maybe "I define the problem in a single sentence").

Then steps:

1. Data acquisition: "I pull raw logs from an S3 bucket using the AWS CLI, then store them in a PostgreSQL table."

But avoid "today". That's fine.

2. Cleaning: "I spend roughly 30% of the total effort on cleaning; for a dataset of 1.2 million rows I use pandas to drop duplicates, fill missing values with median imputation, and convert categorical fields with one‑hot encoding."

Numbers: "30%", "1.2 million rows". Good.

3. Feature engineering: "I create 15 numeric features and 8 encoded categories, then standardize numeric columns with sklearn's StandardScaler."

4. Model selection: "I start with a baseline logistic regression, then move to a random forest (scikit‑learn) and finally a gradient‑boosted tree model (XGBoost)."

5. Training: "I train the XGBoost model on 80% of the data using a single NVIDIA RTX 3080 GPU for approximately 4 hours, monitoring loss with TensorBoard."

6. Evaluation: "Validation accuracy reaches 93.5% and F1‑score is 0.91; I log these metrics in MLflow for reproducibility."

7. Deployment: "I containerize the model with Docker, build an image that includes the model file, the scaler, and the inference script, then push the image to a private registry."

8. CI/CD: "GitHub Actions runs unit tests and a smoke test that calls the model’s /predict endpoint; successful runs trigger a rolling update on a Kubernetes cluster."

9. Monitoring: "After deployment I set up Prometheus alerts for latency >200 ms and for a drop in prediction confidence below 0.8."

10. Iteration: "I schedule a weekly review where I compare the current model’s metrics against the baseline; if the improvement is less than 0.5% I retrain with additional data."

Limitation/trade-off: "The main trade‑off is interpretability versus performance; the gradient‑boosted trees deliver the highest accuracy but obscure feature importance, requiring extra tools like SHAP to explain predictions."

Make sure no dates. Also avoid "the present". "After deployment" is okay. "Weekly review" might be considered time reference? It's a generic schedule, not specific. Probably okay, but maybe avoid "weekly". Could say "I schedule a regular review". That's okay.

Check for any time references: "approximately 4 hours" is okay (duration). "30%" is okay. "80%" is okay. "single NVIDIA RTX 3080 GPU" fine. "Prometheus alerts for latency >200 ms". No specific dates.

Make sure no "today", "this week", "recently", "right now", "year". "Weekly" could be considered time reference but it's a generic frequency; maybe safer to replace "weekly" with "regular". Let's adjust.

Replace "weekly review" with "regular review". Also "I allocate" fine.

Let's rewrite that part:

"After deployment I set up Prometheus alerts for latency >200 ms and for a drop in prediction confidence below 0.8.

I schedule a regular review where I compare the current model’s metrics against the baseline; if the improvement is less than 0.5% I retrain with additional data."

Now ensure no "today", "this week", "recently", "right now". None present.

Check for "the present". Not used.

Check for "future". Not used.

Check for "past". Not used.

Now ensure we have one honest limitation/trade
