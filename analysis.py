import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 1. Veri Setini Oluşturma (Senin kağıda yazdığın veriler)
data = {
    'Uyku_Saati': [8, 9, 4, 5, 7, 3, 2.5, 6.5, 10, 4.5],
    'Hata_Orani': [4, 2, 37, 22, 10, 45, 50, 12, 1, 35]
}

df = pd.DataFrame(data)

# 2. İstatistiksel Analiz
correlation, p_value = stats.pearsonr(df['Uyku_Saati'], df['Hata_Orani'])
slope, intercept, r_value, p_value, std_err = stats.linregress(df['Uyku_Saati'], df['Hata_Orani'])

print(f"--- Analiz Sonuçları ---")
print(f"Korelasyon Katsayısı (r): {correlation:.4f}")
print(f"Ortalama Uyku: {df['Uyku_Saati'].mean()} saat")
print(f"Ortalama Hata: %{df['Hata_Orani'].mean()}")

# 3. Görselleştirme (LinkedIn ve Portfolyo İçin)
plt.figure(figsize=(10, 6))
sns.set_style("darkgrid") # Modern bir görünüm için

# Veri noktaları ve regresyon çizgisi
plot = sns.regplot(x='Uyku_Saati', y='Hata_Orani', data=df, 
            scatter_kws={'s':100, 'color':'#e74c3c'}, 
            line_kws={'color':'#2c3e50'})

plt.title(f'Uyku ve Hata Oranı İlişkisi\n(Pearson r: {correlation:.2f})', fontsize=16)
plt.xlabel('Uyku Süresi (Saat)', fontsize=12)
plt.ylabel('Hata Oranı (%)', fontsize=12)

# Grafiği kaydet
plt.savefig('uyku_analiz_sonucu.png', dpi=300)
plt.show()