import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="ECE R100 Pro",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ ECE R100 PRO")
st.subheader("Yüksek Voltaj İzolasyon Direnci Denetleyicisi")

st.caption("Elektrikli ve hibrit araç teknolojileri")

st.sidebar.header("🚗 Araç Bilgileri")

arac = st.sidebar.selectbox(
    "Araç tipi",
    ["Elektrikli", "Hibrit", "Plug-in hibrit"]
)

marka = st.sidebar.text_input("Marka")
model = st.sidebar.text_input("Model")
batarya = st.sidebar.number_input(
    "Nominal batarya gerilimi (V)",
    min_value=0.0,
    value=400.0
)

tab1, tab2, tab3 = st.tabs([
    "🔍 Denetleyici",
    "📚 Mevzuat ve Eğitim",
    "ℹ️ Proje"
])

with tab1:

    st.header("1. Elektriksel Sistem Seçimi")

    sistem = st.selectbox(
        "Sistem mimarisi",
        [
            "Ayrılmış DC bara",
            "Ayrılmış AC bara",
            "Galvanik bağlı AC ve DC",
            "Bağlı AC ve DC - koruma doğrulanmış"
        ]
    )

    if sistem == "Ayrılmış DC bara":
        limit = 100
    elif sistem == "Bağlı AC ve DC - koruma doğrulanmış":
        limit = 100
    else:
        limit = 500

    if sistem == "Bağlı AC ve DC - koruma doğrulanmış":
        st.warning(
            "Bu seçenek yalnızca ilgili ECE R100 "
            "ilave koruma şartları doğrulandıysa seçilmelidir."
        )

    st.header("2. Ölçüm Bilgileri")

    voltaj = st.number_input(
        "Çalışma gerilimi (V)",
        min_value=0.1,
        value=400.0
    )

    birim = st.selectbox(
        "İzolasyon direnci birimi",
        ["Ω", "kΩ", "MΩ"]
    )

    r_plus = st.number_input(
        "Pozitif kutup izolasyon direnci",
        min_value=0.0,
        value=100000.0
    )

    r_minus = st.number_input(
        "Negatif kutup izolasyon direnci",
        min_value=0.0,
        value=100000.0
    )

    belirsizlik = st.slider(
        "Ölçüm belirsizliği (%)",
        0.0, 20.0, 5.0
    )

    if st.button("⚡ Denetimi Başlat", type="primary"):

        carpan = {"Ω": 1, "kΩ": 1000, "MΩ": 1000000}[birim]

        rp = r_plus * carpan
        rn = r_minus * carpan

        # Basitleştirilmiş paralel direnç modeli
        if rp + rn > 0:
            esdeger = (rp * rn) / (rp + rn)
        else:
            esdeger = 0

        oran = esdeger / voltaj

        minimum = voltaj * limit

        alt_deger = oran * (1 - belirsizlik / 100)

        st.divider()
        st.header("3. Denetim Sonuçları")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "İzolasyon oranı",
            f"{oran:.2f} Ω/V"
        )

        col2.metric(
            "Minimum kriter",
            f"{limit} Ω/V"
        )

        col3.metric(
            "Minimum direnç",
            f"{minimum:,.0f} Ω"
        )

        st.metric(
            "Temkinli alt oran",
            f"{alt_deger:.2f} Ω/V"
        )

        if oran < limit:

            durum = "KRİTER SAĞLANMADI"
            st.error(durum)

        elif alt_deger < limit:

            durum = "SINIRDA - İNCELEME GEREKLİ"
            st.warning(durum)

        else:

            durum = "ÖRNEK KRİTER SAĞLANDI"
            st.success(durum)

        st.progress(min(oran / limit, 1.0))

        st.info(
            "Paralel direnç modeli eğitim amaçlıdır. "
            "Gerçek ölçüm ve değerlendirme ilgili "
            "Annex 5A yöntemi ve araç mimarisine göre yapılmalıdır."
        )

        rapor = f"""
ECE R100 PRO - ÖN DEĞERLENDİRME

Tarih: {datetime.now()}

Araç tipi: {arac}
Marka: {marka}
Model: {model}
Nominal batarya gerilimi: {batarya} V

Sistem: {sistem}
Çalışma gerilimi: {voltaj} V

Pozitif direnç: {rp} ohm
Negatif direnç: {rn} ohm

Eşdeğer direnç: {esdeger:.2f} ohm
İzolasyon oranı: {oran:.2f} ohm/V
Minimum kriter: {limit} ohm/V
Minimum direnç: {minimum:.2f} ohm

Ölçüm belirsizliği: %{belirsizlik}
Alt oran: {alt_deger:.2f} ohm/V

SONUÇ: {durum}

Eğitim amaçlı ön değerlendirmedir.
Resmi uygunluk belgesi değildir.
"""

        st.download_button(
            "📥 Denetim Raporunu İndir",
            rapor,
            "ece_r100_test_raporu.txt"
        )

with tab2:

    st.header("ECE R100 Nedir?")

    st.write(
        "Elektrikli araçların elektriksel güvenliği "
        "ve çekiş bataryasıyla ilgili tip onayı "
        "gerekliliklerini içeren Birleşmiş Milletler "
        "araç düzenlemesidir."
    )

    st.header("İzolasyon Direnci")

    st.latex(r"\rho=\frac{R}{U}")

    st.write("R: İzolasyon direnci (Ω)")
    st.write("U: Çalışma gerilimi (V)")
    st.write("ρ: İzolasyon oranı (Ω/V)")

    st.header("Örnek Hesaplama")

    st.write("Çalışma gerilimi: 400 V")
    st.write("İzolasyon direnci: 200.000 Ω")
    st.write("İzolasyon oranı: 500 Ω/V")

    st.warning(
        "Gerçek yüksek voltaj ölçümleri yalnızca "
        "yetkili kişiler tarafından yapılmalıdır."
    )

    st.link_button(
        "Resmi ECE R100 Mevzuatı",
        "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A42024X1955"
    )

with tab3:

    st.header("Projenin Amacı")

    st.write(
        "Elektrikli ve hibrit araçlardaki yüksek "
        "voltaj izolasyon direncini hesaplamak ve "
        "ilgili referans kriterlerle karşılaştırmak."
    )

    st.write("Yazılım dili: Python")
    st.write("Arayüz: Streamlit")
    st.write("Mevzuat: UN ECE R100")
    st.write("Kullanım: Eğitim ve ön değerlendirme")

    st.error(
        "Bu yazılım resmi tip onayı vermez ve "
        "gerçek ölçüm cihazının yerine geçmez."
    )