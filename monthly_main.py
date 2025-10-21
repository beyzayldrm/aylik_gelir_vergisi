import streamlit as st

st.set_page_config(page_title="2025 Aylık Gelir Vergisi Hesaplama", page_icon="💰", layout="centered")
st.markdown(
    "<h1 style='text-align:center; color:#007ACC;'>💰 2025 Gelir Vergisi Hesaplama</h1>",
    unsafe_allow_html=True
)

salary = st.number_input("Lütfen Aylık Brüt Gelirinizi Giriniz (TL): ", min_value=0.0, step=1000.0)
oran1 = [0.15, 0.2, 0.27, 0.35, 0.4]
oran2 = [0.15, 0.27, 0.35, 0.40]
gelir1 = [158000, 330000, 1200000, 4300000]
gelir2 = [158000, 330000, 800000, 4300000]

total_salary = 0
vergi = []
prev_vergi = 0

type = st.radio("Gelir Türü Seçiniz", ["Ücretli (Bordrolu)", "Ücret Dışı"], horizontal=True)

if st.button("💡 Hesapla"):
    if salary <= 0:
        st.warning("Lütfen geçerli bir maaş giriniz.")
    else:
        if type == "Ücretli (Bordrolu)":
            for i in range(1, 13):
                total_salary += salary
                if total_salary <= gelir1[0]:
                    total_vergi = total_salary * oran1[0]
                elif total_salary <= gelir1[1]:
                    total_vergi = (total_salary - gelir1[0]) * oran1[1] + gelir1[0] * oran1[0]
                elif total_salary <= gelir1[2]:
                    total_vergi = (total_salary - gelir1[1]) * oran1[2] + (gelir1[1] - gelir1[0]) * oran1[1] + gelir1[0] * oran1[0]
                elif total_salary <= gelir1[3]:
                    total_vergi = (total_salary - gelir1[2]) * oran1[3] + (gelir1[2] - gelir1[1]) * oran1[2] + (gelir1[1] - gelir1[0]) * oran1[1] + gelir1[0] * oran1[0]
                else:
                    total_vergi = (total_salary - gelir1[3]) * oran1[4] + (gelir1[3] - gelir1[2]) * oran1[3] + (gelir1[2] - gelir1[1]) * oran1[2] + (gelir1[1] - gelir1[0]) * oran1[1] + gelir1[0] * oran1[0]

                monthly_vergi = total_vergi - prev_vergi
                prev_vergi = total_vergi
                vergi.append(monthly_vergi)

        else:
            for i in range(1, 13):
                total_salary += salary
                if total_salary <= gelir2[0]:
                    total_vergi = total_salary * oran2[0]
                elif total_salary <= gelir2[1]:
                    total_vergi = (total_salary - gelir2[0]) * oran2[1] + gelir2[0] * oran2[0]
                elif total_salary <= gelir2[2]:
                    total_vergi = (total_salary - gelir2[1]) * oran2[2] + (gelir2[1] - gelir2[0]) * oran2[1] + gelir2[0] * oran2[0]
                elif total_salary <= gelir2[3]:
                    total_vergi = (total_salary - gelir2[2]) * oran2[3] + (gelir2[2] - gelir2[1]) * oran2[2] + (gelir2[1] - gelir2[0]) * oran2[1] + gelir2[0] * oran2[0]
                else:
                    total_vergi = (total_salary - gelir2[3]) * oran2[3] + (gelir2[3] - gelir2[2]) * oran2[3] + (gelir2[2] - gelir2[1]) * oran2[2] + (gelir2[1] - gelir2[0]) * oran2[1] + gelir2[0] * oran2[0]

                monthly_vergi = total_vergi - prev_vergi
                prev_vergi = total_vergi
                vergi.append(monthly_vergi)

        toplam_vergi = sum(vergi)
        st.markdown(
            f"""
            <div style="
                padding: 15px;
                border-radius: 10px;
                text-align: center;
                box-shadow: 0px 2px 10px #d0d0d0;">
                <h3 style="color:#007ACC;">Sonuç Özeti</h3>
                <p style="font-size:15px;">💼 Gelir Türü: <b>{type}</b></p>
                <p style="font-size:15px;">📆 Yıllık Brüt Gelir: <b>{total_salary:,.2f} TL</b></p>
                <p style="font-size:15px;">📉 Toplam Vergi: <b style="color:#C0392B;">{toplam_vergi:,.2f} TL</b></p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # --- Aylık detay tablosu ---
        st.subheader("📊 Aylık Gelir Vergisi Dağılımı")
        for i, v in enumerate(vergi, start=1):
            st.write(f"{i}. Ay: {v:,.2f} TL")
