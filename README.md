# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href= "https://www.fiap.com.br/"><img src="../assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Admnistração Paulista" border="0" width=40% height=40%></a>
</p>

<br>

# Sistema de Recomendação de Culturas Agrícolas

## Capítulo 10 - A primeira técnica de aprendizado de máquina

### 👨‍🎓 Integrantes:
- Diogo Ferreira Pereira 
- André Victor Gonçalves Toledo 
- Johnathan da Cruz Gatt
- Laisa Cristina Capodifoglio Andrade
- Filipe Augusto Lima Silva

### 👩‍🏫 Professores:
**Tutor(a)**
- Sabrina Otoni

**Coordenador(a)**
- ANDRÉ GODOI CHIOVATO

## 📜 Descrição

Este projeto implementa um sistema inteligente de recomendação de culturas agrícolas utilizando técnicas de Machine Learning. O objetivo é determinar qual cultura é mais adequada para determinadas condições de solo e clima, auxiliando agricultores na tomada de decisões estratégicas.

O sistema analisa 7 variáveis ambientais (Nitrogênio, Fósforo, Potássio, temperatura, umidade, pH e precipitação) para recomendar a melhor cultura entre 22 opções disponíveis. Foram implementados e comparados 5 algoritmos diferentes: Regressão Logística, Árvore de Decisão, Random Forest, SVM e KNN.

Após análise comparativa, o Random Forest foi selecionado como modelo final por apresentar a melhor performance (99.55% de acurácia). O sistema final oferece uma interface interativa que permite aos usuários inserir condições específicas e receber recomendações precisas com nível de confiança.

O projeto demonstra a aplicação prática de IA no agronegócio, combinando conhecimento técnico em machine learning com insights agronômicos para resolver problemas reais do setor agrícola.

## 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

- <b>dados</b>: Contém o dataset `Atividade_Cap10_produtos_agricolas.csv` com 2.200 amostras de condições agrícolas e culturas correspondentes.

- <b>algoritmos_ml.md</b>: Documentação completa da análise comparativa dos 5 algoritmos implementados, incluindo justificativas técnicas, implementações e resultados detalhados.

- <b>analise_graficos_agricultura.md</b>: Análise exploratória dos dados com visualizações gráficas, distribuições das features e identificação de padrões nos dados agrícolas.

- <b>perfil_ideal_3_culturas.md</b>: Estudo específico do perfil ideal de condições para arroz, milho e algodão baseado em análise estatística dos dados.

- <b>validacao_final.md</b>: Documentação técnica completa do sistema final, explicando a arquitetura, funcionamento do Random Forest e validação dos resultados.

- <b>escolha_cultura.py</b>: Sistema principal de recomendação implementado em Python, oferecendo interface interativa para predição de culturas.

- <b>aprendizadoMaquina.ipynb</b>: Notebook Jupyter com toda a análise exploratória, implementação dos algoritmos e processo de seleção do modelo final.

- <b>README.md</b>: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

## 🔧 Como executar o código

### Pré-requisitos:
- Python 3.8 ou superior
- Bibliotecas: pandas, scikit-learn, numpy

### Instalação e execução:

1. **Clone o repositório ou baixe os arquivos**
   ```bash
   # Navegue até o diretório do projeto
   cd "Cap 10 - A primeira técnica de aprendizado de máquina"
   ```

2. **Instale as dependências**
   ```bash
   pip install pandas scikit-learn numpy
   ```

3. **Execute o sistema de recomendação**
   ```bash
   python escolha_cultura.py
   ```

4. **Siga as instruções na tela**
   - O sistema mostrará um exemplo de predição
   - Digite as condições de solo e clima quando solicitado
   - Receba a recomendação da cultura mais adequada

### Exemplo de uso:
```
Nitrogênio (N): 90
Fósforo (P): 42
Potássio (K): 43
Temperatura (°C): 20.87
Umidade (%): 82.0
pH do solo: 6.5
Precipitação (mm): 202.93

🌱 CULTURA RECOMENDADA: rice
📊 Confiança da predição: 96.72%
```

## 🗃 Histórico de lançamentos

* 1.0.0 - 05/11/2024
    * Sistema completo de recomendação de culturas
    * Implementação e comparação de 5 algoritmos de ML
    * Seleção do Random Forest como modelo final (99.55% acurácia)
    * Interface interativa para predições
    * Documentação completa do projeto

## 📋 Licença

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/agodoi/template">MODELO GIT FIAP</a> por <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://fiap.com.br">Fiap</a> está licenciado sobre <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>
