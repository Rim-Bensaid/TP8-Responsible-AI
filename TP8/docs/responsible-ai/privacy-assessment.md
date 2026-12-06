# Privacy Assessment

## 1. Objectif

Cette évaluation vise à analyser les risques liés à la confidentialité des données utilisées pour entraîner et évaluer le modèle de prédiction de l'échec scolaire.

L'objectif est d'étudier l'apport de la confidentialité différentielle (*Differential Privacy*), notamment à travers le mécanisme de Laplace et une régression logistique différentiellement privée.

## 2. Mécanisme de Laplace

### 2.1 Principe

Le mécanisme de Laplace permet de protéger les données sensibles en ajoutant un bruit aléatoire aux résultats d'une requête statistique.

Le bruit suit une distribution de Laplace dont le paramètre d'échelle dépend de deux éléments :

- La sensibilité de la requête.
- Le budget de confidentialité ε (epsilon).

Pour une sensibilité Δf, le paramètre d'échelle est :

\[
b = \frac{\Delta f}{\varepsilon}
\]

Une faible valeur d'epsilon implique une protection plus forte, mais également une quantité de bruit plus importante.

### 2.2 Expérimentation

L'expérience consiste à comparer l'erreur absolue moyenne observée avec l'erreur théorique pour différentes valeurs d'epsilon.

| Epsilon | Erreur observée | Erreur théorique |
|---:|---:|---:|
| 0.01 | 112.324378 | 100 |
| 0.1 | 11.232438 | 10 |
| 1 | 1.123244 | 1 |
| 10 | 0.112324 | 0.1 |

### 2.3 Analyse

Les résultats montrent une diminution de l'erreur absolue moyenne lorsque la valeur d'epsilon augmente.

L'erreur observée reste légèrement supérieure à l'erreur théorique, ce qui peut s'expliquer par les variations aléatoires du mécanisme et le nombre limité de répétitions.

Cette expérience confirme le compromis entre confidentialité et précision :

- Un epsilon faible apporte une meilleure protection, mais introduit davantage de bruit.
- Un epsilon élevé réduit le bruit, mais offre une garantie de confidentialité moins forte.

## 3. Composition du budget de confidentialité

Lorsqu'un système effectue plusieurs requêtes protégées par confidentialité différentielle, les budgets de confidentialité doivent être composés.

Deux situations principales sont distinguées :

### 3.1 Composition séquentielle

Lorsque plusieurs requêtes sont effectuées sur les mêmes individus, les budgets s'additionnent.

\[
\varepsilon_{total} = \sum_{i=1}^{n} \varepsilon_i
\]

Par exemple, pour trois requêtes utilisant chacune ε = 0.1 :

\[
\varepsilon_{total} = 0.1 + 0.1 + 0.1 = 0.3
\]

### 3.2 Composition parallèle

Lorsque les requêtes concernent des groupes d'individus disjoints, le budget global correspond au maximum des budgets individuels.

\[
\varepsilon_{total} = \max(\varepsilon_1,\ldots,\varepsilon_n)
\]

Cette propriété permet de limiter le budget global lorsque les données sont réparties en sous-ensembles disjoints.

### 3.3 Impact du bruit sur les statistiques

Pour un mécanisme de Laplace avec une sensibilité égale à 1 et ε = 0.1 :

\[
b = \frac{1}{0.1} = 10
\]

L'erreur absolue moyenne théorique est donc de 10.

Pour une statistique portant sur un groupe de 30 individus, ce niveau de bruit représente :

\[
\frac{10}{30}\times 100 = 33.33\%
\]

Cela montre que le bruit peut avoir un impact important sur les statistiques calculées à partir de petits groupes.

## 4. Régression logistique différentiellement privée

### 4.1 Principe

Une régression logistique différentiellement privée a été entraînée à l'aide de la bibliothèque `diffprivlib`.

Contrairement à une régression logistique classique, cette approche intègre un mécanisme de protection de la confidentialité pendant l'apprentissage.

L'objectif est de limiter l'influence des données individuelles sur le modèle entraîné.

### 4.2 Configuration expérimentale

Les paramètres et résultats de référence sont les suivants :

| Paramètre | Valeur |
|---|---:|
| Bibliothèque | diffprivlib |
| Norme de normalisation (`data_norm`) | 5.1591569 |
| Accuracy non privée | 0.7675 |
| Valeurs d'epsilon testées | 0.1, 1, 10 |
| AUC obtenue | 0.8065817 |

### 4.3 Résultats

Les performances obtenues pour différentes valeurs d'epsilon sont présentées ci-dessous.

| Epsilon | Accuracy privée |
|---:|---:|
| 0.1 | 0.6600 |
| 1 | 0.7550 |
| 10 | 0.7642 |

### 4.4 Analyse des résultats

Les résultats montrent que l'accuracy du modèle privé augmente avec la valeur d'epsilon.

- **ε = 0.1 :** l'accuracy atteint 0.66. La protection de la confidentialité est plus forte, mais la dégradation des performances est importante.
- **ε = 1 :** l'accuracy atteint 0.755, une valeur proche de celle du modèle non privé.
- **ε = 10 :** l'accuracy atteint 0.7642, presque identique à celle du modèle non privé (0.7675).

L'AUC obtenue est de 0.8066. Elle indique une capacité de discrimination satisfaisante du modèle sur les données évaluées.

Cette expérience met en évidence le compromis entre confidentialité et utilité du modèle. Plus le budget epsilon est faible, plus la protection est forte, mais plus les performances peuvent être affectées.

## 5. Risques et limites identifiés

Plusieurs risques doivent être pris en considération :

- **Réidentification :** certaines informations peuvent permettre de retrouver indirectement l'identité d'un individu.
- **Divulgation d'informations :** les statistiques et les résultats produits peuvent révéler des informations sensibles.
- **Petits groupes :** l'ajout de bruit peut fortement affecter les statistiques calculées sur des populations réduites.
- **Dégradation des performances :** une protection trop stricte peut réduire la qualité des prédictions.
- **Composition des budgets :** la multiplication des requêtes peut augmenter le budget total de confidentialité.

## 6. Recommandations

Pour renforcer la protection des données, les mesures suivantes sont recommandées :

1. Limiter la collecte aux données réellement nécessaires.
2. Éviter de publier des statistiques concernant des groupes de très petite taille.
3. Définir un budget de confidentialité adapté au niveau de protection recherché.
4. Suivre le budget epsilon global lorsque plusieurs requêtes sont effectuées.
5. Comparer systématiquement les performances des modèles privés et non privés.
6. Éviter de diffuser des données individuelles ou des informations permettant leur identification.

## 7. Conclusion

Les expérimentations montrent que la confidentialité différentielle constitue une approche pertinente pour limiter les risques de divulgation d'informations personnelles.

Le mécanisme de Laplace illustre directement le compromis entre le niveau de confidentialité et la précision des statistiques.

La régression logistique différentiellement privée confirme également ce compromis : avec ε = 10, les performances restent proches du modèle non privé, tandis qu'avec ε = 0.1, la dégradation est plus importante.

La confidentialité différentielle représente donc un outil intéressant pour développer des systèmes d'intelligence artificielle plus responsables, à condition de choisir soigneusement les paramètres de protection et de surveiller leur impact sur les performances.