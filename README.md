# 📊 Previsão de Temperatura com Séries Temporais

## 📌 Descrição
Este projeto tem como objetivo prever a **temperatura horária** para a cidade de São Paulo, utilizando dados coletados da **Open-Meteo API** e técnicas de **análise de séries temporais**.
A solução explora a decomposição de tendência, sazonalidade e resíduo, e utiliza o **Prophet** para realizar previsões para as próximas 24 horas.

## 🎯 Objetivos
- Coletar dados de temperatura em tempo real de uma fonte confiável (Open-Meteo).
- Explorar o comportamento da **série temporal**, **identificando tendências** e **padrões sazonais**.
- Construir um **modelo preditivo** para prever as próximas 24 horas.
- Gerar **visualizações claras** para comunicação dos resultados.

## 🗂️ Estrutura do Projeto

```
projeto-series-temporais/
├── data/
│   └── raw/dados_climaticos.csv        # Dados coletados da API Open-Meteo
├── notebooks/
│   └── previsao_temperatura.ipynb # Modelagem, análise e visualização
├── assets/                        # Gráfico e imagens geradasyp
├── src/
│   └── coleta_dados.py            # Script para coletar dados da API
├── requirements.txt
└── README.md

```

## 🔧 Ferramentas Utilizadas
- **Python 3.14+**
- **Pandas** – Manipulação de dados
- **Matplotlib / Seaborn** – Visualização de dados
- **Statsmodels** – Decomposição de série temporal
- **Prophet** – Modelagem e previsão
- **Requests** – Coleta de dados da API Open-Meteo
- **Jupyter Notebook** – Documentação da análise

## 📊 Principais Insights

### Como a temperatura se comporta ao longo do tempo?
Observa-se uma **tendência cíclica diária** (mínimo no início da manhã e máximo à tarde). A temperatura acompanha o padrão típico de um ciclo circadiano.

![Temperatura Horária São Paulo](assets/temperatura_horaria_sp.png)

---

### Existem picos ou vales em horários específicos?
- Sim — os dados mostram picos de temperatura por volta das **14h-15h** e os vales por volta das 5h-6h, coerente com o padrão climático esperado.

![Decomposição de Componentes](assets/decomposicao_temp_sp.png)

---

### É possível prever a temperatura das próximas 24h?
- Sim — o modelo **Prophet** conseguiu prever a série com boa aderência aos dados históricos, respeitando o padrão de sazonalidade diário.

![Previsão de Temperatura](assets/forecast.png)

---

### Como essas previsões podem apoiar decisões?Principais Mercados
- As previsões podem ser usadas para **planejamento de eventos externos**, **gestão de energia** (ar-condicionado/aquecimento), e **agendamento de transporte/logística**.

![Componentes Previsão](assets/components.png)

---

## 📊 Resultados

### Tendência e Sazonalidade

A decomposição da série mostrou que existe uma forte sazonalidade diária, com picos e vales consistentes ao longo do tempo.

### Previsão

O Prophet foi treinado e gerou previsões coerentes para as próximas 24 horas, acompanhando o comportamento histórico.

## Próximos Passos
- Coletar dados de períodos mais longos para melhorar a **robustez da previsão**.

- Adicionar variáveis adicionais (precipitação, vento, umidade) para **previsão multivariada**.

- Implementar **execução agendada** (cron job) para atualizar **previsões automaticamente**.

- Criar dashboard interativo com **Streamlit** para visualização em tempo real.

## 📌 Como Reproduzir
```bash
git clone https://github.com/GabrielButti/Projeto-EDA-Vendas.git
cd Projeto-EDA-Vendas
pip install -r requirements.txt
python src/coleta_dados.py
jupyter notebook notebooks/previsao_temperatura.ipynb