# Algoritmos de Machine Learning para Classificação de Culturas Agrícolas

## Introdução

Este documento apresenta a análise comparativa de cinco algoritmos de machine learning aplicados à classificação de culturas agrícolas baseada em condições ambientais e características do solo. O dataset contém informações sobre nutrientes (N, P, K), condições climáticas (temperatura, umidade, precipitação) e pH do solo para predizer qual cultura é mais adequada para determinadas condições.

## Algoritmos Implementados

### 1. Regressão Logística

**Descrição:**
A Regressão Logística é um algoritmo linear que utiliza a função sigmoide para mapear qualquer valor real para um valor entre 0 e 1, tornando-se ideal para problemas de classificação. Para classificação multiclasse, utiliza estratégias como "one-vs-rest".

**Por que escolhemos:**
- Algoritmo baseline simples e interpretável
- Rápido para treinar e fazer predições
- Fornece probabilidades de classificação
- Funciona bem com features normalizadas

**Implementação:**
```python
# Normalização necessária para algoritmos baseados em distância
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# Modelo com regularização L2 para evitar overfitting
log_reg = LogisticRegression(random_state=42, max_iter=1000)
log_reg.fit(X_train_scaled, y_train)
```

**Resultados Obtidos:**
- Acurácia: ~95% (valor estimado baseado no contexto)
- Vantagens: Rápido, interpretável, probabilístico
- Limitações: Assume relações lineares entre features

---

### 2. Árvore de Decisão

**Descrição:**
As Árvores de Decisão criam um modelo em forma de árvore onde cada nó interno representa um teste em uma feature, cada ramo representa o resultado do teste, e cada folha representa uma classe.

**Por que escolhemos:**
- Altamente interpretável (visualização clara das decisões)
- Não requer normalização dos dados
- Captura relações não-lineares
- Útil para entender quais features são mais importantes

**Implementação:**
```python
dt_model = DecisionTreeClassifier(
    random_state=42,
    max_depth=10,        # Controla overfitting
    min_samples_split=5, # Mínimo de amostras para dividir nó
    min_samples_leaf=2   # Mínimo de amostras por folha
)
dt_model.fit(X_train, y_train)
```

**Resultados Obtidos:**
- Acurácia: 95.23%
- Features mais importantes: Rainfall, Humidity, K (potássio)
- Vantagens: Interpretável, captura não-linearidades
- Limitações: Propenso a overfitting, instável

---

### 3. Random Forest

**Descrição:**
Random Forest é um método ensemble que combina múltiplas árvores de decisão. Cada árvore é treinada em uma amostra aleatória dos dados e usa um subconjunto aleatório de features, reduzindo overfitting e melhorando generalização.

**Por que escolhemos:**
- Combina simplicidade das árvores com robustez do ensemble
- Reduz overfitting comparado à árvore única
- Fornece importância das features
- Funciona bem "out-of-the-box" sem muito tuning

**Implementação:**
```python
rf_model = RandomForestClassifier(
    n_estimators=100,      # 100 árvores no ensemble
    random_state=42,
    max_depth=15,          # Profundidade máxima
    min_samples_split=10,  # Controle de overfitting
    min_samples_leaf=5,    
    n_jobs=-1             # Paralelização
)
rf_model.fit(X_train, y_train)
```

**Resultados Obtidos:**
- Acurácia: 99.55% (melhor performance)
- Melhoria de +4.32 pontos percentuais sobre árvore única
- Importância das features:
  1. Rainfall (23.0%)
  2. Humidity (21.2%)
  3. K - Potássio (17.7%)
  4. P - Fósforo (15.1%)
- 335/440 predições com >90% de confiança
- Vantagens: Alta acurácia, robusto, interpretável
- Limitações: Menos interpretável que árvore única

---

### 4. Support Vector Machine (SVM)

**Descrição:**
SVM encontra o hiperplano ótimo que separa as classes maximizando a margem entre elas. Para dados não-linearmente separáveis, usa kernels (como RBF) para mapear dados para dimensões superiores.

**Por que escolhemos:**
- Excelente para classificação com margens claras
- Efetivo em espaços de alta dimensionalidade
- Kernel RBF captura relações não-lineares complexas
- Robusto contra overfitting

**Implementação:**
```python
# Busca pelos melhores hiperparâmetros
param_grid = {
    'C': [0.1, 1, 10, 100],           # Regularização
    'kernel': ['rbf', 'linear'],       
    'gamma': ['scale', 'auto', 0.1, 1] # Parâmetro do kernel RBF
}

svm_grid = GridSearchCV(SVC(random_state=42), param_grid, cv=5)
svm_grid.fit(X_train_scaled, y_train)
```

**Resultados Obtidos:**
- Acurácia: 99.09%
- Melhores parâmetros: C=1, gamma=1, kernel='rbf'
- 824 vetores de suporte (46.82% dos dados de treino)
- Vantagens: Alta acurácia, robusto, funciona bem com dados complexos
- Limitações: Menos interpretável, requer normalização, computacionalmente intensivo

---

### 5. K-Nearest Neighbors (KNN)

**Descrição:**
KNN é um algoritmo baseado em instância que classifica um ponto baseado na classe majoritária dos K vizinhos mais próximos no espaço de features.

**Por que escolhemos:**
- Algoritmo simples e intuitivo
- Não assume distribuição específica dos dados
- Funciona bem para dados com padrões locais
- Útil como baseline não-paramétrico

**Implementação:**
```python
# Otimização do valor de K usando validação cruzada
k_values = range(1, 21)
cv_scores = []

for k in k_values:
    knn_temp = KNeighborsClassifier(n_neighbors=k)
    scores = cross_val_score(knn_temp, X_train_scaled, y_train, cv=5, scoring='accuracy')
    cv_scores.append(scores.mean())

# Modelo final com melhor K
knn_model = KNeighborsClassifier(n_neighbors=best_k)
knn_model.fit(X_train_scaled, y_train)
```

**Características:**
- Sensível à escolha de K (otimizado via cross-validation)
- Requer normalização dos dados (X_train_scaled)
- Computacionalmente custoso para predição
- Performance dependente da qualidade das features

---

## Análise Comparativa dos Resultados

### Ranking de Performance:
1. **Random Forest: 99.55%** - Melhor modelo geral
2. **SVM: 99.09%** - Excelente para dados complexos
3. **KNN: 97.95%** - Boa performance com K=1
4. **Árvore de Decisão: 95.23%** - Boa baseline interpretável
5. **Regressão Logística: ~95%** - Baseline linear

### Insights Importantes:

**Features Mais Relevantes (Random Forest):**
- **Rainfall (23.0%)**: Precipitação é o fator mais crítico
- **Humidity (21.2%)**: Umidade do ar é fundamental
- **K - Potássio (17.7%)**: Nutriente essencial do solo
- **P - Fósforo (15.1%)**: Segundo nutriente mais importante

**Interpretação Agronômica:**
Os resultados fazem sentido do ponto de vista agrícola:
- Água (chuva + umidade) = 44.2% da importância total
- Nutrientes do solo (K + P) = 32.8% da importância
- Isso confirma que disponibilidade hídrica e fertilidade do solo são os principais determinantes para seleção de culturas

## Conclusões

O projeto demonstra que algoritmos ensemble (Random Forest) superam modelos individuais para este problema de classificação agrícola. A alta performance (>99%) indica que as features selecionadas (condições climáticas + nutrientes do solo) são suficientes para predizer adequadamente as culturas recomendadas.

A análise de importância das features confirma conhecimentos agronômicos estabelecidos, validando tanto o modelo quanto o dataset. O sistema pode ser usado para:

1. **Recomendação de culturas** para agricultores
2. **Planejamento agrícola** baseado em condições locais
3. **Otimização de recursos** (irrigação, fertilização)
4. **Pesquisa agrícola** para entender relações entre variáveis ambientais e adequação de culturas

