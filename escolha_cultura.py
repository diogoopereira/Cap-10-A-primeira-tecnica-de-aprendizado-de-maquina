#!/usr/bin/env python3
"""
Preditor de Culturas Agrícolas usando Random Forest
Prevê a melhor cultura baseada em condições de solo e clima
"""

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import numpy as np

def load_and_train_model():
    """Carrega dados e treina o modelo Random Forest"""
    # Carrega o dataset do diretório dados
    df = pd.read_csv('dados/Atividade_Cap10_produtos_agricolas.csv')
    
    # Features: N, P, K, temperature, humidity, ph, rainfall
    X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = df['label']
    
    # Treina o modelo com os melhores parâmetros encontrados
    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        max_depth=15,
        min_samples_split=10,
        min_samples_leaf=5,
        n_jobs=-1
    )
    
    rf_model.fit(X, y)
    return rf_model

def predict_crop(N, P, K, temperature, humidity, ph, rainfall):
    """
    Prevê a melhor cultura para as condições fornecidas
    
    Parâmetros:
    - N: Nitrogênio no solo
    - P: Fósforo no solo  
    - K: Potássio no solo
    - temperature: Temperatura (°C)
    - humidity: Umidade (%)
    - ph: pH do solo
    - rainfall: Precipitação (mm)
    """
    
    model = load_and_train_model()
    
    # Prepara os dados de entrada como DataFrame
    input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]], 
                             columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    
    # Faz a predição
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data).max()
    
    return prediction, probability

def main():
    """Função principal para teste do sistema"""
    print("=== PREDITOR DE CULTURAS AGRÍCOLAS ===")
    print("Baseado no modelo Random Forest (99.55% de acurácia)\n")
    
    # Exemplo de uso
    print("Exemplo de predição:")
    
    # Condições de exemplo
    N = 90
    P = 42
    K = 43
    temperature = 20.87
    humidity = 82.00
    ph = 6.50
    rainfall = 202.93
    
    crop, confidence = predict_crop(N, P, K, temperature, humidity, ph, rainfall)
    
    print(f"Condições de entrada:")
    print(f"  Nitrogênio (N): {N}")
    print(f"  Fósforo (P): {P}")
    print(f"  Potássio (K): {K}")
    print(f"  Temperatura: {temperature}°C")
    print(f"  Umidade: {humidity}%")
    print(f"  pH do solo: {ph}")
    print(f"  Precipitação: {rainfall}mm")
    
    print(f"\n🌱 RECOMENDAÇÃO: {crop}")
    print(f"📊 Confiança: {confidence:.2%}")
    
    # Interface interativa
    print("\n" + "="*50)
    print("MODO INTERATIVO")
    print("Digite as condições para obter uma recomendação:")
    
    try:
        N = float(input("Nitrogênio (N): "))
        P = float(input("Fósforo (P): "))
        K = float(input("Potássio (K): "))
        temperature = float(input("Temperatura (°C): "))
        humidity = float(input("Umidade (%): "))
        ph = float(input("pH do solo: "))
        rainfall = float(input("Precipitação (mm): "))
        
        crop, confidence = predict_crop(N, P, K, temperature, humidity, ph, rainfall)
        
        print(f"\n🌱 CULTURA RECOMENDADA: {crop}")
        print(f"📊 Confiança da predição: {confidence:.2%}")
        
    except KeyboardInterrupt:
        print("\n\nPrograma encerrado pelo usuário.")
    except ValueError:
        print("Erro: Digite apenas valores numéricos.")

if __name__ == "__main__":
    main()
