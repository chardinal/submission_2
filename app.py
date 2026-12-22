import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Deteksi Dropout - Jaya Jaya Institut", page_icon="🎓")
model = joblib.load("model/model.joblib")
st.title("🎓 Deteksi Risiko Dropout")
st.caption("Alat bantu memilih mahasiswa untuk dibimbing, bukan penentu keputusan akademik.")

v = {}
for s, label in (("1st", "1"), ("2nd", "2")):
    st.subheader(f"Semester {label}")
    a, b, c = st.columns(3)
    enrolled = a.number_input("SKS/mata kuliah diambil", 0, 30, 6, key=f"e{s}")
    approved = b.number_input("Mata kuliah lulus", 0, 30, 5, key=f"a{s}")
    grade = c.number_input("Rata-rata nilai (0-20)", 0.0, 20.0, 12.0, key=f"g{s}")
    v[f"Curricular_units_{s}_sem_enrolled"] = enrolled
    v[f"Curricular_units_{s}_sem_approved"] = approved
    v[f"Curricular_units_{s}_sem_grade"] = grade

st.subheader("Profil mahasiswa")
v["Age_at_enrollment"] = st.number_input("Usia saat mendaftar", 16, 75, 20)
v["Admission_grade"] = st.number_input("Nilai masuk (0-200)", 0.0, 200.0, 127.0)
yes = lambda q, d="Tidak": int(st.radio(q, ["Tidak", "Ya"], index=int(d == "Ya"), horizontal=True) == "Ya")
v["Tuition_fees_up_to_date"] = yes("Pembayaran kuliah lancar?", "Ya")
v["Debtor"] = yes("Memiliki tunggakan/utang?")
v["Scholarship_holder"] = yes("Penerima beasiswa?")
v["Gender"] = int(st.radio("Jenis kelamin", ["Perempuan", "Laki-laki"], horizontal=True) == "Laki-laki")

if st.button("Prediksi", type="primary"):
    p = model.predict_proba(pd.DataFrame([v])[list(model.feature_names_in_)])[0, 1]
    st.metric("Probabilitas dropout", f"{p:.1%}")
    if p >= 0.5:
        st.error("Berisiko tinggi: jadwalkan bimbingan.")
    else:
        st.success("Risiko rendah: lanjutkan pemantauan rutin.")
