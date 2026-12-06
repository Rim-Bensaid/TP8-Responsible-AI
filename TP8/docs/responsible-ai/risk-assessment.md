# Risk Assessment – Student Failure Risk Prediction

## 1. Scope

This assessment identifies the main risks associated with developing and using an AI-based student failure-risk prediction system.

The analysis considers technical, ethical, organizational and privacy-related risks.

## 2. Risk Register

| Risk | Potential impact | Mitigation |
|---|---|---|
| Socioeconomic bias | Unequal treatment of student groups | Fairness audits and mitigation techniques |
| False positive predictions | Students may be incorrectly classified as at risk | Human review before intervention |
| False negative predictions | Students needing support may not be identified | Monitor recall and review missed cases |
| Proxy discrimination | Contextual features may indirectly encode sensitive information | Analyze correlations and feature importance |
| Data privacy breach | Exposure of sensitive student information | Access control, minimization and privacy protection |
| Lack of explainability | Students and staff may not understand predictions | SHAP explanations and clear documentation |
| Over-reliance on predictions | Automated decisions may replace educational judgment | Human oversight and explicit usage policies |
| Model degradation | Performance may decrease as student populations change | Periodic evaluation and monitoring |

## 3. Main Findings

The fairness evaluation identified disparities in selection rates and error rates between socioeconomic groups.

The baseline model achieved an accuracy of 76.50%, but the ThresholdOptimizer reduced accuracy to 69.92% while improving equality of error rates.

The explainability analysis identified academic performance and attendance as the most influential features.

The privacy experiments demonstrated the trade-off between privacy protection and statistical utility when using the Laplace mechanism.

These findings show that predictive performance alone is insufficient to determine whether the system is safe and appropriate for educational use.

## 4. Risk Mitigation Strategy

The following measures are recommended:

1. Conduct regular fairness evaluations across relevant student groups.
2. Require human validation before taking action based on a prediction.
3. Protect student information through access restrictions and data minimization.
4. Document model behavior, limitations and intended use.
5. Monitor performance and data changes over time.
6. Provide clear explanations of the system's purpose and limitations.
7. Establish a process for reviewing and contesting decisions.

## 5. Overall Assessment

The system presents meaningful risks related to fairness, privacy, explainability and inappropriate reliance on automated predictions.

It should be considered a decision-support tool rather than an autonomous decision-making system.

Deployment requires human oversight, continuous monitoring and appropriate safeguards.