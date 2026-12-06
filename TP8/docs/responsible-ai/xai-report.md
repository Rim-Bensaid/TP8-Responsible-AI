# Explainability Report – Student Failure Risk Prediction

## 1. Objective

The objective of this report is to understand how the student failure-risk prediction model produces its predictions.

Explainability techniques help identify the most influential features and make model behavior easier to interpret.

## 2. Global Feature Importance

Permutation importance was used to evaluate the contribution of each feature to model performance.

Results:

| Feature | Permutation importance |
|---|---:|
| note_s1 | 0.103167 |
| assiduite | 0.053833 |
| heures_plateforme | 0.016833 |
| zone_lycee | 0.011667 |
| salarie | 0.000333 |

The most influential feature is `note_s1`, followed by `assiduite`.

This indicates that academic performance and attendance play an important role in the model's predictions.

`heures_plateforme` and `zone_lycee` have smaller contributions, while `salarie` has almost no measured contribution.

The correlation between `zone_lycee` and `A` is 0.60, which suggests that some contextual variables may carry overlapping information.

## 3. Local Explainability with SHAP

SHAP was used to examine individual predictions.

Three examples were selected:

- True Positive: index 3.
- False Positive: index 5.
- False Negative: index 17.

These cases illustrate different prediction outcomes:

- True Positive: the model correctly identifies a student who experiences failure.
- False Positive: the model predicts a high failure risk for a student who does not experience failure.
- False Negative: the model fails to identify a student who experiences failure.

Local explanations help identify which features contribute to an individual prediction.

## 4. Limitations

SHAP and permutation importance provide useful information about model behavior, but they do not establish causal relationships.

Correlated features may share or redistribute importance. A feature with low importance does not necessarily have no relationship with the prediction.

Furthermore, explainability does not automatically guarantee fairness or the absence of discriminatory effects.

## 5. Conclusion

The explainability analysis identifies academic performance and attendance as the most influential variables.

Combining global feature importance with individual SHAP explanations makes the model more interpretable.

However, these explanations should be considered alongside fairness, privacy and human oversight requirements.