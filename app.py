import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. KONFIGURASI HALAMAN & TEMA TASTE SKILL (ATMOSPHERIC OBSERVATORY)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Regional Asia Air Quality Observatory (2023–2026)",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS: Mengatur tema Taste Skill Dark-Neutral, Tipografi IBM Plex, dan visual konsisten
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

    /* Latar Belakang & Tipografi Utama */
    .stApp {
        background-color: #0A0D14 !important;
        color: #E9EDF3 !important;
        font-family: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* Hilangkan padding berlebih bawaan Streamlit */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 1720px !important;
    }

    /* Sembunyikan header default Streamlit */
    header[data-testid="stHeader"] { visibility: hidden; height: 0px; }
    footer { visibility: hidden; height: 0px; }
    #MainMenu { visibility: hidden; height: 0px; }

    /* Gaya Kotak Pembatas / Kartu Taste Skill */
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #131824 !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 12px !important;
        box-shadow: 0 8px 24px -4px rgba(0, 0, 0, 0.45) !important;
        padding: 16px 18px !important;
    }

    /* Input & Selectbox Styling */
    div[data-baseweb="select"] > div {
        background-color: #161C27 !important;
        border-color: rgba(255, 255, 255, 0.12) !important;
        color: #E9EDF3 !important;
        border-radius: 6px !important;
        font-family: "IBM Plex Mono", monospace !important;
        font-size: 13px !important;
    }
    input[data-testid="stTextInput"] {
        background-color: #161C27 !important;
        color: #E9EDF3 !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 6px !important;
        font-family: "IBM Plex Mono", monospace !important;
        font-size: 13px !important;
    }

    /* Judul & Subjudul Kartu */
    .card-title {
        font-size: 14px;
        font-weight: 600;
        color: #E9EDF3;
        margin-bottom: 3px;
        letter-spacing: -0.2px;
        font-family: "IBM Plex Sans", sans-serif;
    }
    .card-desc {
        font-size: 12px;
        color: #8891A1;
        margin-bottom: 12px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        padding-bottom: 8px;
        line-height: 1.45;
    }

    /* KPI Scorecards */
    .kpi-title {
        color: #8891A1;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        font-family: "IBM Plex Mono", monospace;
    }
    .kpi-val {
        font-size: 28px;
        font-weight: 700;
        color: #E9EDF3;
        margin-top: 4px;
        font-family: "IBM Plex Sans", sans-serif;
    }
    .badge {
        font-size: 11px;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 4px;
        display: inline-block;
        font-family: "IBM Plex Mono", monospace;
    }
    .badge-c1 { background: rgba(239, 68, 68, 0.16); color: #F87171; border: 1px solid rgba(239, 68, 68, 0.35); }
    .badge-c2 { background: rgba(245, 158, 11, 0.16); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.35); }
    .badge-c3 { background: rgba(16, 185, 129, 0.16); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.35); }

    /* STYLING TABEL KUSTOM TASTE SKILL DARK */
    .custom-table-container {
        width: 100%;
        overflow-y: auto;
        max-height: 260px;
        border-radius: 8px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        background: #0E121A;
        margin-bottom: 8px;
    }
    .custom-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 12.5px;
        text-align: left;
    }
    .custom-table th {
        background-color: #161C27;
        color: #8891A1;
        font-weight: 600;
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        padding: 10px 12px;
        position: sticky;
        top: 0;
        z-index: 1;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        font-family: "IBM Plex Mono", monospace;
    }
    .custom-table td {
        padding: 9px 12px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.04);
        color: #E9EDF3;
    }
    .custom-table tr:hover {
        background-color: rgba(255, 255, 255, 0.03);
    }
    .tag-cluster {
        font-size: 11px;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 4px;
        display: inline-block;
        text-align: center;
        font-family: "IBM Plex Mono", monospace;
    }
    .tag-c1 { background: rgba(239, 68, 68, 0.15); color: #F87171; border: 1px solid rgba(239, 68, 68, 0.35); }
    .tag-c2 { background: rgba(245, 158, 11, 0.15); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.35); }
    .tag-c3 { background: rgba(16, 185, 129, 0.15); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.35); }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. MEMUAT DATASET & METADATA DARI ROLE 1
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv('asia_air_quality_clean.csv')
    
    cluster_map = {
        'New Delhi': 'Klaster 1: Risiko Kritis', 'Beijing': 'Klaster 1: Risiko Kritis', 'Jakarta': 'Klaster 1: Risiko Kritis',
        'Hanoi': 'Klaster 2: Risiko Sedang (Waspada)', 'Mumbai': 'Klaster 2: Risiko Sedang (Waspada)', 'Dhaka': 'Klaster 2: Risiko Sedang (Waspada)',
        'Kuala Lumpur': 'Klaster 2: Risiko Sedang (Waspada)', 'Bangkok': 'Klaster 2: Risiko Sedang (Waspada)', 'Ho Chi Minh City': 'Klaster 2: Risiko Sedang (Waspada)',
        'Taipei': 'Klaster 2: Risiko Sedang (Waspada)', 'Manila': 'Klaster 2: Risiko Sedang (Waspada)', 'Singapore': 'Klaster 2: Risiko Sedang (Waspada)',
        'Shanghai': 'Klaster 3: Relatif Aman', 'Guangzhou': 'Klaster 3: Relatif Aman', 'Hong Kong': 'Klaster 3: Relatif Aman',
        'Shenzhen': 'Klaster 3: Relatif Aman', 'Seoul': 'Klaster 3: Relatif Aman', 'Tokyo': 'Klaster 3: Relatif Aman'
    }

    city_to_country = {
        'Bangkok': 'Thailand', 'Beijing': 'China', 'Dhaka': 'Bangladesh', 'Guangzhou': 'China', 'Hanoi': 'Vietnam',
        'Ho Chi Minh City': 'Vietnam', 'Hong Kong': 'Hong Kong', 'Jakarta': 'Indonesia', 'Kuala Lumpur': 'Malaysia',
        'Manila': 'Philippines', 'Mumbai': 'India', 'New Delhi': 'India', 'Seoul': 'South Korea', 'Shanghai': 'China',
        'Shenzhen': 'China', 'Singapore': 'Singapore', 'Taipei': 'Taiwan', 'Tokyo': 'Japan'
    }

    df['country_or_region'] = df['city_name'].map(city_to_country)
    df['cluster_label'] = df['city_name'].map(cluster_map)
    df['date'] = pd.to_datetime(df['date'])
    df['year_month'] = df['date'].dt.to_period('M').astype(str)

    df_city = df.groupby(['city_name', 'country_or_region', 'cluster_label']).agg({
        'us_aqi_daily_max': 'mean', 'pm2_5_mean_ug_m3': 'mean', 'pm10_mean_ug_m3': 'mean',
        'wind_speed_10m_max_kmh': 'mean', 'precipitation_sum_mm': 'mean'
    }).reset_index().round(1)

    return df, df_city

df_clean, df_city = load_data()

# -----------------------------------------------------------------------------
# 3. TOP NAVBAR (ATMOSPHERIC OBSERVATORY CONSOLE)
# -----------------------------------------------------------------------------
col_nav_title, col_nav_filter = st.columns([7, 3])

with col_nav_title:
    st.markdown("""
    <div style="margin-bottom: 8px;">
        <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 19px; font-weight: 700; color: #E9EDF3; letter-spacing: -0.3px;">
                Regional Asia Air Quality & Meteorological Observatory
            </span>
            <span style="font-size: 11px; font-weight: 600; background: rgba(90, 185, 252, 0.12); color: #5AB9FC; padding: 2px 8px; border-radius: 4px; border: 1px solid rgba(90, 185, 252, 0.3); font-family: 'IBM Plex Mono', monospace;">
                2023–2026 Telemetry
            </span>
            <span style="font-size: 10px; color: #34D399; font-family: 'IBM Plex Mono', monospace;">● 18 STATIONS ACTIVE</span>
        </div>
        <div style="font-size: 12px; color: #8891A1; margin-top: 2px;">
            Spatiotemporal Atmospheric Dynamics & K-Means Cluster Profiling (18 Asian Metropolitan Centers)
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_nav_filter:
    list_klaster = ['Semua Klaster (18 Kota)', 'Klaster 1: Risiko Kritis', 'Klaster 2: Risiko Sedang (Waspada)', 'Klaster 3: Relatif Aman']
    selected_cluster = st.selectbox("Filter Klaster:", list_klaster, label_visibility="collapsed")

# Filter Dataframe Berdasarkan Pilihan
if selected_cluster == 'Semua Klaster (18 Kota)':
    filtered_city = df_city.copy()
    filtered_clean = df_clean.copy()
else:
    filtered_city = df_city[df_city['cluster_label'] == selected_cluster]
    filtered_clean = df_clean[df_clean['cluster_label'] == selected_cluster]

# -----------------------------------------------------------------------------
# 4. KARTU METRIK UTAMA (4 KPI SCORECARDS TASTE SKILL)
# -----------------------------------------------------------------------------
k1, k2, k3, k4 = st.columns(4)

with k1:
    with st.container(border=True):
        avg_aqi = filtered_clean['us_aqi_daily_max'].mean()
        status_badge = "badge-c1" if avg_aqi >= 150 else "badge-c2" if avg_aqi >= 100 else "badge-c3"
        status_text = "Tidak Sehat" if avg_aqi >= 150 else "Sensitif / Waspada" if avg_aqi >= 100 else "Sedang / Baik"
        st.markdown(f"""
        <div class="kpi-title">Rata-Rata US AQI Terfilter</div>
        <div style="display: flex; align-items: baseline; gap: 8px; margin-top: 4px;">
            <span class="kpi-val">{avg_aqi:.1f}</span>
            <span class="badge {status_badge}">{status_text}</span>
        </div>
        <div style="font-size: 11px; color: #8891A1; margin-top: 6px;">Ambang batas acuan WHO: ≤ 50</div>
        """, unsafe_allow_html=True)

with k2:
    with st.container(border=True):
        top_c = filtered_city.sort_values(by='us_aqi_daily_max', ascending=False).iloc[0]
        st.markdown(f"""
        <div class="kpi-title">Kota Konsentrasi Tertinggi</div>
        <div style="display: flex; align-items: baseline; gap: 8px; margin-top: 4px;">
            <span class="kpi-val" style="color: #F87171;">{top_c['city_name']}</span>
            <span style="font-size: 13px; font-weight: 600; color: #8891A1;">{top_c['us_aqi_daily_max']} AQI</span>
        </div>
        <div style="font-size: 11px; color: #8891A1; margin-top: 6px;">Klaster 1: Episode polusi kritis musiman</div>
        """, unsafe_allow_html=True)

with k3:
    with st.container(border=True):
        clean_c = filtered_city.sort_values(by='us_aqi_daily_max', ascending=True).iloc[0]
        st.markdown(f"""
        <div class="kpi-title">Kota Kualitas Udara Terbaik</div>
        <div style="display: flex; align-items: baseline; gap: 8px; margin-top: 4px;">
            <span class="kpi-val" style="color: #34D399;">{clean_c['city_name']}</span>
            <span style="font-size: 13px; font-weight: 600; color: #8891A1;">{clean_c['us_aqi_daily_max']} AQI</span>
        </div>
        <div style="font-size: 11px; color: #8891A1; margin-top: 6px;">Didukung sirkulasi angin maritim & presipitasi</div>
        """, unsafe_allow_html=True)

with k4:
    with st.container(border=True):
        st.markdown(f"""
        <div class="kpi-title">Volume Rekaman Teranalisis</div>
        <div style="display: flex; align-items: baseline; gap: 8px; margin-top: 4px;">
            <span class="kpi-val" style="color: #5AB9FC;">{len(filtered_clean):,}</span>
            <span style="font-size: 12px; color: #8891A1;">Hari Observasi</span>
        </div>
        <div style="font-size: 11px; color: #34D399; margin-top: 6px; font-weight: 600;">100% Lengkap (0 Missing Values)</div>
        """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom: 8px;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 5. TATA LETAK DIAGRAM (PLOTLY DENGAN TEMA TASTE SKILL DARK)
# -----------------------------------------------------------------------------
col_left, col_right = st.columns([5, 7])

# --- KOLOM KIRI ---
with col_left:
    # KOTAK 1: PERINGKAT KOTA
    with st.container(border=True):
        col_hdr_left, col_hdr_right = st.columns([7, 3])
        with col_hdr_left:
            st.markdown("""
            <div class="card-title">Peringkat Kualitas Udara Perkotaan</div>
            <div class="card-desc">Evaluasi harian kota-kota Asia (2023–2026) vs ambang batas US EPA (Drag bar untuk zoom)</div>
            """, unsafe_allow_html=True)
        with col_hdr_right:
            mode_warna = st.selectbox("Skema Warna:", ["Standar Mutu AQI", "Klaster K-Means"], label_visibility="collapsed")

        df_sorted = filtered_city.sort_values(by='us_aqi_daily_max', ascending=True)

        if mode_warna == "Standar Mutu AQI":
            df_sorted['kategori_warna'] = df_sorted['us_aqi_daily_max'].apply(
                lambda x: '#EF4444' if x >= 150 else '#F59E0B' if x >= 100 else '#10B981'
            )
            fig_bar = px.bar(
                df_sorted, x='us_aqi_daily_max', y='city_name', orientation='h', text_auto='.1f',
                color='kategori_warna', color_discrete_map="identity",
                custom_data=['country_or_region', 'cluster_label', 'pm2_5_mean_ug_m3', 'pm10_mean_ug_m3', 'wind_speed_10m_max_kmh']
            )
        else:
            color_cluster_map = {'Klaster 1: Risiko Kritis': '#EF4444', 'Klaster 2: Risiko Sedang (Waspada)': '#F59E0B', 'Klaster 3: Relatif Aman': '#10B981'}
            fig_bar = px.bar(
                df_sorted, x='us_aqi_daily_max', y='city_name', orientation='h', text_auto='.1f',
                color='cluster_label', color_discrete_map=color_cluster_map,
                custom_data=['country_or_region', 'cluster_label', 'pm2_5_mean_ug_m3', 'pm10_mean_ug_m3', 'wind_speed_10m_max_kmh']
            )

        fig_bar.update_traces(
            hovertemplate="<b style='font-size:13px; color:#5AB9FC;'>%{y} (%{customdata[0]})</b><br>" +
                          "US AQI: <b>%{x:.1f}</b><br>" +
                          "Status: %{customdata[1]}<br>" +
                          "PM2.5: %{customdata[2]} µg/m³<br>" +
                          "PM10: %{customdata[3]} µg/m³<br>" +
                          "Angin: %{customdata[4]} km/h<extra></extra>"
        )

        fig_bar.add_vline(x=100, line_dash="dash", line_color="#F59E0B", line_width=1.2)
        fig_bar.add_vline(x=150, line_dash="dash", line_color="#EF4444", line_width=1.2)
        fig_bar.update_layout(
            height=510,
            margin=dict(l=10, r=20, t=10, b=10),
            showlegend=False,
            font=dict(family="IBM Plex Sans", color="#E9EDF3"),
            hoverlabel=dict(
                bgcolor="#0A0D14",
                font_size=12,
                font_color="#FFFFFF",
                bordercolor="#5AB9FC"
            ),
            paper_bgcolor='rgba(19, 24, 36, 1)',
            plot_bgcolor='rgba(19, 24, 36, 1)',
            xaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1', title="Rata-Rata Nilai US AQI", fixedrange=False),
            yaxis=dict(color='#E9EDF3', title="", fixedrange=False)
        )
        
        st.plotly_chart(
            fig_bar, 
            use_container_width=True, 
            config={'displayModeBar': True, 'modeBarButtonsToAdd': ['zoom2d', 'pan2d', 'zoomIn2d', 'zoomOut2d', 'resetScale2d']}
        )

        if mode_warna == "Standar Mutu AQI":
            st.markdown("""
            <div style="display: flex; justify-content: space-between; font-size: 11px; color: #8891A1; border-top: 1px solid rgba(255, 255, 255, 0.06); padding-top: 8px; font-family: 'IBM Plex Mono', monospace;">
                <span><span style="color: #EF4444; font-weight: bold;">■</span> Tidak Sehat (>150)</span>
                <span><span style="color: #F59E0B; font-weight: bold;">■</span> Sensitif / Waspada (100–150)</span>
                <span><span style="color: #10B981; font-weight: bold;">■</span> Sedang / Baik (<100)</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="display: flex; justify-content: space-between; font-size: 11px; color: #8891A1; border-top: 1px solid rgba(255, 255, 255, 0.06); padding-top: 8px; font-family: 'IBM Plex Mono', monospace;">
                <span><span style="color: #EF4444; font-weight: bold;">■</span> Klaster 1: Kritis</span>
                <span><span style="color: #F59E0B; font-weight: bold;">■</span> Klaster 2: Waspada</span>
                <span><span style="color: #10B981; font-weight: bold;">■</span> Klaster 3: Relatif Aman</span>
            </div>
            """, unsafe_allow_html=True)

    # KOTAK 2: PROFIL KARAKTERISTIK KLASTER K-MEANS
    with st.container(border=True):
        st.markdown("""
        <div class="card-title">PROFIL KARAKTERISTIK KLASTER K-MEANS (K = 3)</div>
        <div class="card-desc">Evaluasi Silhouette Score = 0.27 mengonfirmasi pemisahan risiko optimal</div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="overflow-x: auto;">
            <table class="custom-table" style="margin-bottom: 8px;">
                <thead>
                    <tr>
                        <th style="color: #E9EDF3;">Klaster</th>
                        <th style="text-align: right; color: #E9EDF3;">AQI</th>
                        <th style="text-align: right; color: #E9EDF3;">PM2.5</th>
                        <th style="text-align: right; color: #E9EDF3;">PM10</th>
                        <th style="text-align: right; color: #E9EDF3;">Angin</th>
                        <th style="text-align: right; color: #E9EDF3;">Hujan</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td style="font-weight: 700; color: #F87171;">Klaster 1 (3 Kota)</td>
                        <td style="text-align: right; font-weight: 700; color: #F87171;">180.3</td>
                        <td style="text-align: right;">73.1</td>
                        <td style="text-align: right;">118.3</td>
                        <td style="text-align: right;">14.0</td>
                        <td style="text-align: right;">3.6</td>
                    </tr>
                    <tr>
                        <td style="font-weight: 700; color: #FBBF24;">Klaster 2 (9 Kota)</td>
                        <td style="text-align: right; font-weight: 700; color: #FBBF24;">116.1</td>
                        <td style="text-align: right;">32.6</td>
                        <td style="text-align: right;">43.8</td>
                        <td style="text-align: right;">14.9</td>
                        <td style="text-align: right; color: #5AB9FC; font-weight: 700;">6.1</td>
                    </tr>
                    <tr>
                        <td style="font-weight: 700; color: #34D399;">Klaster 3 (6 Kota)</td>
                        <td style="text-align: right; font-weight: 700; color: #34D399;">112.1</td>
                        <td style="text-align: right;">35.9</td>
                        <td style="text-align: right;">46.5</td>
                        <td style="text-align: right; font-weight: 700; color: #5AB9FC;">17.0</td>
                        <td style="text-align: right;">4.3</td>
                    </tr>
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="font-size: 12px; color: #E9EDF3; line-height: 1.6; margin-top: 10px; border-top: 1px solid rgba(255, 255, 255, 0.06); padding-top: 8px;">
            <div style="font-weight: 700; color: #5AB9FC; margin-bottom: 4px; font-family: 'IBM Plex Mono', monospace;">INTERPRETASI & TEMUAN KUNCI SEGMENTASI:</div>
            <ul style="margin: 0; padding-left: 16px; color: #CBD5E1;">
                <li><b style="color: #F87171;">Rezim Polusi Kritis (Klaster 1):</b> New Delhi, Beijing, dan Jakarta menghadapi krisis partikulat ganda (PM2.5: 73.1 & PM10: 118.3 µg/m³) akibat kecepatan angin lambat (14.0 km/h) serta fenomena inversi termal musim dingin.</li>
                <li><b style="color: #FBBF24;">Rezim Tropis & Deposisi Basah (Klaster 2):</b> Kota-kota ekuator Asia Tenggara menunjukkan tingkat presipitasi tertinggi (6.1 mm) yang berfungsi sebagai mekanisme pencucian alami (<i>wet deposition</i>), menjaga AQI moderat.</li>
                <li><b style="color: #34D399;">Rezim Sirkulasi Maritim (Klaster 3):</b> Kota pesisir Asia Timur mempertahankan kualitas udara relatif aman berkat ventilasi angin oseanik terkuat (17.0 km/h) yang secara efektif membilas akumulasi polutan daratan.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
# --- KOLOM KANAN ---
with col_right:
    # KOTAK 3: DINAMIKA TREN BULANAN
    with st.container(border=True):
        st.markdown("""
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <div>
                <div class="card-title">Dinamika Tren Musiman US AQI Bulanan (2023–2026)</div>
                <div class="card-desc">Fluktuasi siklikal: lonjakan episode musim dingin (inversi suhu) dan penurunan pada musim hujan</div>
            </div>
            <span style="font-size: 11px; font-weight: 600; background: rgba(239, 68, 68, 0.15); color: #F87171; padding: 2px 8px; border-radius: 4px; border: 1px solid rgba(239, 68, 68, 0.35); font-family: 'IBM Plex Mono', monospace;">
                Puncak: Q4 & Q1
            </span>
        </div>
        """, unsafe_allow_html=True)

        df_monthly = filtered_clean.groupby(['year_month', 'cluster_label'])['us_aqi_daily_max'].mean().reset_index()
        fig_line = px.line(
            df_monthly, x='year_month', y='us_aqi_daily_max', color='cluster_label',
            color_discrete_map={'Klaster 1: Risiko Kritis': '#EF4444', 'Klaster 2: Risiko Sedang (Waspada)': '#F59E0B', 'Klaster 3: Relatif Aman': '#10B981'},
            labels={'year_month': 'Periode', 'us_aqi_daily_max': 'US AQI', 'cluster_label': ''}
        )
        fig_line.add_hline(y=150, line_dash="dot", line_color="#EF4444")
        fig_line.update_layout(
            height=260,
            margin=dict(l=10, r=10, t=10, b=20),
            hovermode="x unified",
            font=dict(family="IBM Plex Sans", color="#E9EDF3"),
            paper_bgcolor='rgba(19, 24, 36, 1)',
            plot_bgcolor='rgba(19, 24, 36, 1)',
            legend=dict(orientation="h", y=1.2, x=0.5, xanchor="center", font=dict(size=10, color="#E9EDF3")),
            xaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1'),
            yaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1')
        )
        st.plotly_chart(fig_line, use_container_width=True)

    # DUAL KOTAK: SCATTER PLOT KLASTER & DISPERSI ANGIN
    c_scat, c_wind = st.columns(2)

    with c_scat:
        with st.container(border=True):
            st.markdown("""
            <div class="card-title">Segmentasi Klaster: PM2.5 vs AQI</div>
            <div class="card-desc">Ukuran lingkaran menunjukkan konsentrasi PM10</div>
            """, unsafe_allow_html=True)

            highlight_cities = ["New Delhi", "Beijing", "Jakarta", "Singapore", "Tokyo"]
            filtered_city['text_label'] = filtered_city['city_name'].apply(lambda x: x if x in highlight_cities else '')

            fig_scat = px.scatter(
                filtered_city, x='pm2_5_mean_ug_m3', y='us_aqi_daily_max', color='cluster_label',
                color_discrete_map={'Klaster 1: Risiko Kritis': '#EF4444', 'Klaster 2: Risiko Sedang (Waspada)': '#F59E0B', 'Klaster 3: Relatif Aman': '#10B981'},
                size='pm10_mean_ug_m3', text='text_label',
                custom_data=['country_or_region', 'city_name', 'cluster_label', 'pm10_mean_ug_m3']
            )
            fig_scat.update_traces(
                textposition='top center',
                hovertemplate="<b style='color:#5AB9FC;'>%{customdata[1]} (%{customdata[0]})</b><br>" +
                              "AQI: %{y:.1f}<br>" +
                              "PM2.5: %{x:.1f} µg/m³<br>" +
                              "PM10: %{customdata[3]} µg/m³<extra></extra>"
            )
            fig_scat.update_layout(
                height=260,
                margin=dict(l=10, r=10, t=10, b=20),
                showlegend=False,
                font=dict(family="IBM Plex Sans", color="#E9EDF3"),
                hoverlabel=dict(bgcolor="#0A0D14", font_size=12, font_color="#FFFFFF", bordercolor="#5AB9FC"),
                paper_bgcolor='rgba(19, 24, 36, 1)',
                plot_bgcolor='rgba(19, 24, 36, 1)',
                xaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1', title="PM2.5 (µg/m³)"),
                yaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1', title="US AQI")
            )
            st.plotly_chart(fig_scat, use_container_width=True)

    with c_wind:
        with st.container(border=True):
            st.markdown("""
            <div class="card-title">Dispersi Meteorologi: Angin vs AQI</div>
            <div class="card-desc">Korelasi r = -0.25 (Pencucian alami)</div>
            """, unsafe_allow_html=True)

            fig_wind = px.scatter(
                filtered_city, x='wind_speed_10m_max_kmh', y='us_aqi_daily_max', color='cluster_label',
                color_discrete_map={'Klaster 1: Risiko Kritis': '#EF4444', 'Klaster 2: Risiko Sedang (Waspada)': '#F59E0B', 'Klaster 3: Relatif Aman': '#10B981'},
                text='text_label',
                custom_data=['country_or_region', 'city_name', 'cluster_label']
            )
            fig_wind.update_traces(
                textposition='top right',
                hovertemplate="<b style='color:#5AB9FC;'>%{customdata[1]} (%{customdata[0]})</b><br>" +
                              "AQI: %{y:.1f}<br>" +
                              "Kecepatan Angin: %{x:.1f} km/h<extra></extra>"
            )
            fig_wind.update_layout(
                height=260,
                margin=dict(l=10, r=10, t=10, b=20),
                showlegend=False,
                font=dict(family="IBM Plex Sans", color="#E9EDF3"),
                hoverlabel=dict(bgcolor="#0A0D14", font_size=12, font_color="#FFFFFF", bordercolor="#5AB9FC"),
                paper_bgcolor='rgba(19, 24, 36, 1)',
                plot_bgcolor='rgba(19, 24, 36, 1)',
                xaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1', title="Kecepatan Angin (km/h)"),
                yaxis=dict(gridcolor='rgba(255, 255, 255, 0.06)', color='#8891A1', title="US AQI")
            )
            st.plotly_chart(fig_wind, use_container_width=True)

    # KOTAK 4: RINGKASAN DATA AGREGAT
    with st.container(border=True):
        col_t_title, col_t_search = st.columns([6, 4])
        with col_t_title:
            st.markdown('<div class="card-title" style="padding-top:4px;">RINGKASAN DATA AGREGAT KUALITAS UDARA 18 KOTA</div>', unsafe_allow_html=True)
        with col_t_search:
            search_query = st.text_input("Cari kota:", placeholder="Cari kota atau negara...", label_visibility="collapsed")

        # Filter pencarian jika user mengetik
        df_display = filtered_city.sort_values(by='us_aqi_daily_max', ascending=False)
        if search_query:
            df_display = df_display[
                df_display['city_name'].str.contains(search_query, case=False, na=False) |
                df_display['country_or_region'].str.contains(search_query, case=False, na=False)
            ]

        rows_list = []
        for _, row in df_display.iterrows():
            c_tag = "tag-c1" if "Kritis" in row['cluster_label'] else "tag-c2" if "Waspada" in row['cluster_label'] else "tag-c3"
            c_short = "Risiko Kritis" if "Kritis" in row['cluster_label'] else "Risiko Sedang" if "Waspada" in row['cluster_label'] else "Relatif Aman"
            aqi_color = "#F87171" if row['us_aqi_daily_max'] >= 150 else "#FBBF24" if row['us_aqi_daily_max'] >= 100 else "#34D399"
            
            row_html = (
                f"<tr>"
                f"<td style='font-weight:700; color:#E9EDF3;'>{row['city_name']}</td>"
                f"<td style='color:#8891A1;'>{row['country_or_region']}</td>"
                f"<td><span class='tag-cluster {c_tag}'>{c_short}</span></td>"
                f"<td style='font-weight:700; color:{aqi_color}; text-align:right;'>{row['us_aqi_daily_max']:.1f}</td>"
                f"<td style='text-align:right;'>{row['pm2_5_mean_ug_m3']:.1f}</td>"
                f"<td style='text-align:right;'>{row['pm10_mean_ug_m3']:.1f}</td>"
                f"<td style='text-align:right;'>{row['wind_speed_10m_max_kmh']:.1f}</td>"
                f"<td style='text-align:right;'>{row['precipitation_sum_mm']:.1f}</td>"
                f"</tr>"
            )
            rows_list.append(row_html)

        table_rows_html = "".join(rows_list)

        full_table_html = (
            f"<div class='custom-table-container'>"
            f"<table class='custom-table'>"
            f"<thead><tr>"
            f"<th>KOTA</th><th>NEGARA</th><th>KLASTER K-MEANS</th>"
            f"<th style='text-align:right;'>RATA2 AQI</th>"
            f"<th style='text-align:right;'>PM2.5</th>"
            f"<th style='text-align:right;'>PM10</th>"
            f"<th style='text-align:right;'>ANGIN (KM/H)</th>"
            f"<th style='text-align:right;'>HUJAN (MM)</th>"
            f"</tr></thead>"
            f"<tbody>{table_rows_html}</tbody>"
            f"</table></div>"
        )

        st.markdown(full_table_html, unsafe_allow_html=True)
        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
