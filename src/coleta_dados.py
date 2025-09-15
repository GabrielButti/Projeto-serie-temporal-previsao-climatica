import requests
import pandas as pd

url = "https://api.open-meteo.com/v1/forecast?latitude=-23.55&longitude=-46.63&hourly=temperature_2m"
r = requests.get(url)
data = r.json()['hourly']

df = pd.DataFrame(data)
df.to_csv(r'Projeto-serie-temporal-previsao-climatica/data/raw/dados_climaticos.csv', index=False)
print("Dados climáticos coletados e salvos em 'data/raw/dados_climaticos.csv'")