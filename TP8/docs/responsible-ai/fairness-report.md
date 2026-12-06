# Fairness Report – Student Failure Risk Prediction

## 1. Objective

This report evaluates whether the student failure-risk prediction model produces fair outcomes across different socioeconomic groups.

The analysis focuses on the `milieu_defavorise` attribute and examines differences in prediction rates and classification performance.

## 2. Dataset Overview

The dataset contains 4,000 observations and 7 variables.

The observed failure rates are:

| Group | Number of students | Failure rate |
|---|---:|---:|
| Non-disadvantaged (0) | 2,614 | 25.63% |
| Disadvantaged (1) | 1,386 | 49.93% |

The failure rate is substantially higher in the disadvantaged group. This difference highlights the importance of distinguishing between genuine differences in educational circumstances and potential discrimination introduced by the prediction system.

## 3. Baseline Model

A Gradient Boosting Classifier was trained without using `milieu_defavorise` as an input feature.

Baseline performance:

- Accuracy: 76.50%
- ROC-AUC: 0.8066

Although the model achieves reasonable predictive performance, accuracy alone does not establish fairness.

## 4. Fairness Evaluation

The following metrics were calculated using Fairlearn's MetricFrame.

| Metric | Group 0 | Group 1 | Absolute difference |
|---|---:|---:|---:|
| Selection rate | 0.1936 | 0.4217 | 0.2281 |
| True Positive Rate | 0.4527 | 0.6538 | 0.2011 |
| False Positive Rate | 0.1045 | 0.1884 | 0.0840 |
| Positive Predictive Value | 0.5987 | 0.7771 | 0.1785 |

The results show important differences between the two groups.

The disadvantaged group receives more positive risk predictions. The True Positive Rate is also higher, meaning that the model identifies a larger proportion of students who actually fail in this group.

However, the False Positive Rate is also higher, indicating a greater proportion of incorrect risk alerts among students who do not fail.

These differences indicate that the baseline model does not satisfy the examined group fairness criteria.

## 5. Mitigation Strategy

The ThresholdOptimizer algorithm was applied using the Equalized Odds constraint.

After mitigation:

| Metric | Group 0 | Group 1 | Absolute difference |
|---|---:|---:|---:|
| Selection rate | 0.4217 | 0.5229 | 0.1012 |
| True Positive Rate | 0.7164 | 0.7404 | 0.0240 |
| False Positive Rate | 0.3202 | 0.3043 | 0.0159 |
| Positive Predictive Value | 0.4350 | 0.7097 | 0.2746 |

The differences in True Positive Rate and False Positive Rate are considerably reduced.

However, the accuracy decreases from 76.50% to 69.92%, and the Positive Predictive Value remains different between groups.

The mitigation therefore improves some fairness indicators at the expense of predictive accuracy and does not eliminate every disparity.

## 6. Conclusion

The fairness analysis demonstrates that excluding a sensitive attribute from model training is not sufficient to guarantee fair predictions.

The ThresholdOptimizer improves equality of error rates between groups, but introduces a trade-off between fairness and predictive performance.

The system should therefore be used as a decision-support tool, with regular fairness audits and human review of individual cases.