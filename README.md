# Regional Asia Air Quality & Meteorological Observatory (2023–2026)

Interactive Spatiotemporal Analytics & K-Means Cluster Profiling across 18 Metropolitan Cities in Asia.

---

## Ringkasan Proyek
Proyek ini menginvestigasi dinamika kualitas udara perkotaan (US AQI, PM2.5, PM10) dan kaitannya dengan dispersi meteorologi (kecepatan angin, presipitasi) di 18 kota metropolitan Asia sepanjang periode 2023–2026. Analisis segmentasi dilakukan menggunakan algoritma **K-Means Clustering** multidimensi dengan optimalisasi Silhouette Score.

Dashboard ini dibangun menggunakan **Streamlit** dan **Plotly**, dirancang dengan antarmuka enterprise light-theme, interaktivitas mendalam (pencarian kota, zoom bar, filter klaster), serta kartu metrik informatif.

---

## Karakteristik Klaster (K-Means, k = 3)
* **Klaster 1 (Risiko Kritis):** New Delhi, Beijing, Jakarta (AQI rata-rata >170, dominasi polusi partikulat tinggi musiman).
* **Klaster 2 (Risiko Sedang / Waspada):** Kawasan tropis Asia Tenggara dan Asia Selatan (Hanoi, Mumbai, Dhaka, Kuala Lumpur, Bangkok, HCMC, Taipei, Manila, Singapore) yang dipengaruhi kelembaban ekuator dan presipitasi tinggi.
* **Klaster 3 (Relatif Aman):** Kawasan 4 musim pesisir Asia Timur (Shanghai, Guangzhou, Hong Kong, Shenzhen, Seoul, Tokyo) dengan kecepatan sirkulasi angin maritim tinggi (~17 km/h).

---

## Fitur Utama Dashboard
* **KPI Scorecards:** Rata-rata US AQI, Kota Tertinggi, Kota Terbaik, dan Volume Observasi Harian.
* **Peringkat Kualitas Udara Perkotaan:** Bar chart interaktif dengan toggle skema warna (Standar Mutu US EPA vs Klaster K-Means) dan fitur zoom bar.
* **Dinamika Tren Musiman Bulanan:** Line chart multi-klaster yang memetakan pola siklikal inversi suhu musim dingin (Q4 & Q1).
* **Segmentasi PM2.5 vs AQI & Dispersi Meteorologi:** Scatter plot interaktif untuk evaluasi dampak kecepatan angin terhadap dispersi polutan.
* **Ringkasan Agregat 18 Kota:** Tabel interaktif berfitur pencarian instan dengan badge status risiko.

---

## Cara Menjalankan Secara Lokal

1. **Clone repositori:**
   ```bash
   git clone https://github.com/USERNAME_KAMU/asia-air-quality-observatory.git
   cd asia-air-quality-observatory
   ```

2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Streamlit App:**
   ```bash
   streamlit run app.py
   ```

---

## Tech Stack
* **Language:** Python
* **Web Framework:** Streamlit
* **Interactive Charting:** Plotly Express
* **Data Manipulation:** Pandas
* **Deployment:** Streamlit Community Cloud