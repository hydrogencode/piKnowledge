title: Split data before any model tuning begins
keywords: train test split before tuning, degerlendirme setinin bagimsizligi, erken ayirma
1. Split your dataset into training and test sets before starting any model development.
2. Tune hyperparameters and features using only the training data, or a separate validation split.
3. Evaluate final performance on the test set only once, after tuning is complete.
4. Avoid repeatedly checking test set performance during the tuning process itself.
Pitfalls: tuning a model based on repeated test set performance checks defeats the purpose of having a separate evaluation set, since the test set effectively becomes part of training.
