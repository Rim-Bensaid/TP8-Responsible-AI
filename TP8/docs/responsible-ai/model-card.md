# Model Card – Student Failure Risk Prediction

## 1. Model Details

- **Model name:** Student Failure Risk Prediction
- **Model type:** Gradient Boosting Classifier
- **Task:** Binary classification
- **Target variable:** `echec`
- **Sensitive attribute evaluated:** `milieu_defavorise`
- **Explainability methods:** Permutation Importance and SHAP
- **Fairness framework:** Fairlearn
- **Privacy framework:** diffprivlib

## 2. Intended Use

The model is designed to estimate student failure risk and help educational institutions identify students who may need additional academic support.

It is intended for decision support only.

It must not be used as the sole basis for academic sanctions, exclusion or other consequential decisions.

## 3. Dataset

The dataset contains 4,000 observations and 7 variables.

The analysis includes academic, behavioral and contextual information, such as:

- `note_s1`
- `assiduite`
- `heures_plateforme`
- `zone_lycee`
- `salarie`
- `milieu_defavorise`
- `echec`

The observed failure rate is 25.63% for group 0 and 49.93% for group 1.

## 4. Performance

Baseline model:

| Metric | Result |
|---|---:|
| Accuracy | 76.50% |
| ROC-AUC | 0.8066 |

These results indicate that the model can distinguish between students who experience failure and those who do not, but they do not establish that its predictions are fair or suitable for every individual.

## 5. Fairness Considerations

The baseline evaluation identified disparities between socioeconomic groups.

The ThresholdOptimizer with Equalized Odds reduced the differences in True Positive Rate and False Positive Rate.

However, accuracy decreased from 76.50% to 69.92%, and differences in Positive Predictive Value remained.

Fairness must therefore be monitored continuously.

## 6. Explainability

Permutation importance identified `note_s1` and `assiduite` as the most influential features.

SHAP was used to examine individual predictions, including true positive, false positive and false negative cases.

These explanations improve interpretability but do not establish causality.

## 7. Limitations

- Predictions may be affected by the quality and representativeness of the dataset.
- Group-level fairness metrics do not guarantee fairness for every individual.
- Contextual variables may act as proxies for sensitive characteristics.
- Model performance may change when educational conditions or student populations evolve.
- Privacy-preserving training may introduce a utility trade-off.

## 8. Ethical Considerations

The model should support educational assistance rather than replace human judgment.

Students should not be penalized solely because of a model prediction.

Access to personal information must be restricted, and the system should be subject to regular performance, fairness and privacy audits.

## 9. Deployment Recommendation

Deployment should only be considered after additional validation, privacy review, fairness monitoring and the establishment of human oversight procedures.