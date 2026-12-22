# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan (Jaya Jaya Institut)

## Business Understanding
Jaya Jaya Institut (berdiri sejak 2000) menghadapi tingginya angka dropout dan ingin mendeteksi mahasiswa berisiko sedini mungkin agar bisa dibimbing.

### Permasalahan Bisnis
1. Seberapa besar tingkat dropout?
2. Faktor apa yang berkaitan dengan dropout?
3. Mahasiswa aktif mana yang perlu diprioritaskan?

### Cakupan Proyek
Analisis data, pemodelan klasifikasi, dashboard monitoring, dan prototype Streamlit.

### Persiapan
Sumber data: [students' performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

Setup environment (Python 3.12):
```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Business Dashboard
Sumber data dashboard: `dashboard_data.csv`.

Tautan dashboard: **[ISI TAUTAN LOOKER STUDIO]**

## Menjalankan Sistem Machine Learning
```
streamlit run app.py
```
Tautan prototype: **[ISI TAUTAN STREAMLIT COMMUNITY CLOUD]**

Model: Random Forest, dilatih pada data Dropout vs Graduate. Pada data uji: akurasi 93%, recall dropout 90%, precision dropout 91%, ROC AUC 0,968. Model memakai data sampai semester 2, sehingga belum bisa dipakai untuk mahasiswa yang baru masuk.

## Conclusion
- Dari 4.424 mahasiswa, 32,1% dropout, 49,9% lulus, dan 17,9% masih aktif.
- Capaian akademik paling membedakan: mahasiswa dropout rata-rata hanya lulus 1,94 mata kuliah di semester 2, sedangkan yang lulus 6,18. Jumlah mata kuliah lulus semester 2 adalah fitur terpenting model.
- 86,6% mahasiswa yang pembayaran kuliahnya tidak lancar berakhir dropout (lancar: 24,7%). Pada mahasiswa dengan utang angkanya 62,0%.
- Dropout penerima beasiswa 12,2%, bukan penerima 38,7%.
- Mahasiswa dropout rata-rata lebih tua saat mendaftar (26,1 vs 21,8 tahun pada lulusan).
- Dari 794 mahasiswa aktif, model menandai 391 dengan probabilitas dropout minimal 50%.

Temuan ini menunjukkan hubungan, bukan bukti sebab-akibat.

### Rekomendasi Action Items
- Dampingi mahasiswa aktif berisiko tinggi, mulai dari skor `Dropout_risk` tertinggi.
- Evaluasi setiap akhir semester; beri tutor bagi yang banyak tidak lulus mata kuliah.
- Hubungi mahasiswa yang pembayarannya tersendat dan tawarkan cicilan atau bantuan dana.
- Kaji perluasan beasiswa untuk mahasiswa yang kesulitan finansial.
- Sediakan jadwal fleksibel dan mentoring bagi mahasiswa berusia lebih tua.
