import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Regional Asia Air Quality Observatory (2023–2026)",
    page_icon="🌏",
    layout="wide",
    initial_sidebar_state="expanded",
)

CLUSTER_ORDER = [
    "Klaster 1: Risiko Kritis",
    "Klaster 2: Risiko Sedang (Waspada)",
    "Klaster 3: Relatif Aman",
]

CLUSTER_COLORS = {
    "Klaster 1: Risiko Kritis": "#E15B64",
    "Klaster 2: Risiko Sedang (Waspada)": "#EE9B44",
    "Klaster 3: Relatif Aman": "#56B490",
}


def inject_theme_styles() -> None:
    """Apply cohesive light-observatory tokens, soft surfaces, and 4 KPI accents."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap');

        html, body, [class*="css"] {
            font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, sans-serif;
            color: #18202C;
        }
        .block-container {
            padding-top: 1.4rem !important;
            padding-bottom: 2.2rem !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 1600px !important;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        [data-testid="stSidebar"] {
            border-right: 1px solid rgba(15, 23, 42, 0.06);
        }
        [data-testid="stSidebar"] [role="radiogroup"] label {
            padding: 8px 12px;
            border-radius: 10px;
            margin-bottom: 4px;
            transition: background-color 150ms ease;
        }
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
            background-color: #EEF4FD;
            color: #2D62B5;
            font-weight: 600;
        }
        h1 {
            font-size: 1.75rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.025em !important;
            margin-bottom: 0.15rem !important;
        }
        /* White floating cards over soft #F4F6FA canvas */
        [class*="st-key-card_"] {
            background-color: #FFFFFF !important;
            border: 1px solid rgba(15, 23, 42, 0.07) !important;
            border-radius: 16px !important;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03), 0 8px 24px -12px rgba(15, 23, 42, 0.06);
            padding: 18px 20px !important;
            transition: transform 180ms ease, box-shadow 180ms ease;
        }
        .st-key-card_rec_1:hover, .st-key-card_rec_2:hover, .st-key-card_rec_3:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 28px -12px rgba(15, 23, 42, 0.14);
        }
        .st-key-card_rec_1 { border-top: 4px solid #E15B64 !important; }
        .st-key-card_rec_2 { border-top: 4px solid #EE9B44 !important; }
        .st-key-card_rec_3 { border-top: 4px solid #56B490 !important; }
        .st-key-card_rec_sim [data-testid="stMetric"] {
            background-color: #F8FAFC;
            border: 1px solid rgba(15, 23, 42, 0.07);
            border-radius: 12px;
            padding: 12px 16px;
        }
        [class*="st-key-card_"] h3 {
            font-size: 0.98rem !important;
            font-weight: 600 !important;
            letter-spacing: -0.015em !important;
            color: #18202C !important;
            margin: 0 0 2px 0 !important;
            padding: 0 !important;
        }
        .st-key-card_notes hr {
            margin: 0.45rem 0 !important;
            border-color: rgba(15, 23, 42, 0.06) !important;
        }
        .st-key-card_status [data-testid="stProgress"] {
            margin-top: -0.35rem;
            margin-bottom: 0.45rem;
        }
        /* 4 KPI Cards matching reference palette & soft elevation */
        .st-key-kpi_1, .st-key-kpi_2, .st-key-kpi_3, .st-key-kpi_4 {
            border-radius: 16px !important;
            padding: 16px 18px 10px 18px !important;
            border: none !important;
            box-shadow: 0 10px 22px -12px rgba(15, 23, 42, 0.28);
            transition: transform 180ms ease, box-shadow 180ms ease;
        }
        .st-key-kpi_1:hover, .st-key-kpi_2:hover, .st-key-kpi_3:hover, .st-key-kpi_4:hover {
            transform: translateY(-2px);
            box-shadow: 0 14px 26px -12px rgba(15, 23, 42, 0.34);
        }
        .st-key-kpi_1 {
            background: linear-gradient(145deg, #5289D1 0%, #4377BE 100%) !important;
        }
        .st-key-kpi_2 {
            background: linear-gradient(145deg, #5CBD98 0%, #4BA783 100%) !important;
        }
        .st-key-kpi_3 {
            background: linear-gradient(145deg, #F3A24D 0%, #E58F37 100%) !important;
        }
        .st-key-kpi_4 {
            background: linear-gradient(145deg, #53AFDF 0%, #4099CA 100%) !important;
        }
        .st-key-kpi_row [data-testid="stMetric"] {
            background: transparent !important;
            padding: 0 !important;
            border: none !important;
        }
        .st-key-kpi_row [data-testid="stMetric"],
        .st-key-kpi_row [data-testid="stMetric"] * {
            color: #FFFFFF !important;
        }
        .st-key-kpi_row [data-testid="stMetricLabel"] p {
            font-size: 0.82rem !important;
            font-weight: 500 !important;
            opacity: 0.92;
        }
        .st-key-kpi_row [data-testid="stMetricValue"] {
            font-size: 1.5rem !important;
            font-weight: 700 !important;
            font-variant-numeric: tabular-nums;
            letter-spacing: -0.02em;
            white-space: nowrap;
        }
        .st-key-kpi_row [data-testid="stMetricDelta"] {
            background-color: rgba(255, 255, 255, 0.22);
            padding: 2px 9px;
            border-radius: 999px;
            width: fit-content;
            font-family: "IBM Plex Mono", monospace;
            font-size: 0.72rem !important;
        }
        .st-key-kpi_row [data-testid="stPlotlyChart"],
        .st-key-kpi_row .js-plotly-plot,
        .st-key-kpi_row .plot-container {
            background: transparent !important;
            margin-top: 2px;
        }
        /* Slim rounded progress bars */
        [data-testid="stProgress"] > div > div {
            height: 7px !important;
            border-radius: 999px !important;
            background-color: #EBF0F7 !important;
        }
        [data-testid="stProgress"] > div > div > div {
            border-radius: 999px !important;
            background-color: #56B490 !important;
        }
        /* Clean rounded buttons & inputs */
        .stDownloadButton button {
            border-radius: 10px !important;
            border: 1px solid rgba(15, 23, 42, 0.12) !important;
            font-weight: 500 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load daily telemetry and K-Means cluster assignments from CSV."""
    df_clean = pd.read_csv("asia_air_quality_clean.csv")
    df_cluster = pd.read_csv("hasil_clustering_kota_asia.csv")

    cluster_lookup = df_cluster.set_index("city_name")["cluster_label"].to_dict()
    df_clean["cluster_label"] = df_clean["city_name"].map(cluster_lookup)
    df_clean["date"] = pd.to_datetime(df_clean["date"])
    df_clean["year"] = df_clean["year"].astype(int)

    coords = df_clean.groupby("city_name")[["latitude", "longitude"]].first().reset_index()
    df_city = df_cluster.merge(coords, on="city_name", how="left")
    return df_clean, df_city


def style_plotly(fig, height: int = 360, showlegend: bool = False):
    """Apply crisp light theme and readable typography for reports."""
    fig.update_layout(
        template="plotly_white",
        height=height,
        showlegend=showlegend,
        margin=dict(l=8, r=14, t=34, b=12),
        font=dict(family="Plus Jakarta Sans, sans-serif", size=12, color="#334155"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h",
            y=1.12,
            x=0.5,
            xanchor="center",
            title="",
            font=dict(size=11, color="#475569"),
        ),
        hoverlabel=dict(bgcolor="#18202C", font_color="#FFFFFF", font_size=12),
    )
    fig.update_xaxes(gridcolor="#EEF2F6", zeroline=False, showline=False)
    fig.update_yaxes(gridcolor="#EEF2F6", zeroline=False, showline=False)
    return fig


def filter_datasets(
    df_clean: pd.DataFrame,
    df_city: pd.DataFrame,
    selected_cluster: str,
    year_range: tuple[int, int],
    search_query: str = "",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Filter daily and city-level dataframes consistently."""
    clean_sub = df_clean[
        (df_clean["year"] >= year_range[0]) & (df_clean["year"] <= year_range[1])
    ].copy()

    if selected_cluster != "Semua Klaster (18 Kota)":
        clean_sub = clean_sub[clean_sub["cluster_label"] == selected_cluster]

    if search_query:
        mask_clean = clean_sub["city_name"].str.contains(search_query, case=False, na=False) | clean_sub[
            "country_or_region"
        ].str.contains(search_query, case=False, na=False)
        clean_sub = clean_sub[mask_clean]

    if clean_sub.empty:
        return clean_sub, df_city.iloc[0:0].copy()

    city_sub = (
        clean_sub.groupby(["city_name", "country_or_region", "cluster_label"], as_index=False)
        .agg(
            latitude=("latitude", "first"),
            longitude=("longitude", "first"),
            us_aqi_daily_max=("us_aqi_daily_max", "mean"),
            pm2_5_mean_ug_m3=("pm2_5_mean_ug_m3", "mean"),
            pm10_mean_ug_m3=("pm10_mean_ug_m3", "mean"),
            nitrogen_dioxide_mean_ug_m3=("nitrogen_dioxide_mean_ug_m3", "mean"),
            ozone_mean_ug_m3=("ozone_mean_ug_m3", "mean"),
            temperature_2m_mean_c=("temperature_2m_mean_c", "mean"),
            wind_speed_10m_max_kmh=("wind_speed_10m_max_kmh", "mean"),
            precipitation_sum_mm=("precipitation_sum_mm", "mean"),
        )
        .round(2)
    )
    return clean_sub, city_sub


SHORT_CLUSTER_LABELS = {
    "Klaster 1: Risiko Kritis": "K1 · Kritis",
    "Klaster 2: Risiko Sedang (Waspada)": "K2 · Waspada",
    "Klaster 3: Relatif Aman": "K3 · Aman",
}


def build_city_bar(df_city: pd.DataFrame, color_mode: str):
    """Build sleek horizontal bar chart comparing US AQI ordered Cluster 1 -> 2 -> 3 top-down."""
    cluster_rank_map = {label: idx for idx, label in enumerate(CLUSTER_ORDER)}
    df_sorted = df_city.copy()
    df_sorted["cluster_rank"] = df_sorted["cluster_label"].map(cluster_rank_map).fillna(99)
    # Ascending cluster_rank=False puts Klaster 1 at the top of Plotly's horizontal bar y-axis
    df_sorted = df_sorted.sort_values(["cluster_rank", "us_aqi_daily_max"], ascending=[False, True])
    city_order = df_sorted["city_name"].tolist()
    if color_mode == "Standar Mutu AQI":
        df_sorted["label_warna"] = df_sorted["us_aqi_daily_max"].apply(
            lambda x: "Kritis (>150)" if x >= 150 else "Waspada (100–150)" if x >= 100 else "Aman (<100)"
        )
        color_map = {
            "Kritis (>150)": "#E15B64",
            "Waspada (100–150)": "#EE9B44",
            "Aman (<100)": "#56B490",
        }
        cat_order = ["Kritis (>150)", "Waspada (100–150)", "Aman (<100)"]
    else:
        df_sorted["label_warna"] = df_sorted["cluster_label"].map(SHORT_CLUSTER_LABELS)
        color_map = {
            "K1 · Kritis": "#E15B64",
            "K2 · Waspada": "#EE9B44",
            "K3 · Aman": "#56B490",
        }
        cat_order = ["K1 · Kritis", "K2 · Waspada", "K3 · Aman"]

    fig = px.bar(
        df_sorted,
        x="us_aqi_daily_max",
        y="city_name",
        orientation="h",
        text_auto=".0f",
        color="label_warna",
        color_discrete_map=color_map,
        category_orders={"label_warna": cat_order, "city_name": city_order},
        custom_data=["country_or_region", "pm2_5_mean_ug_m3", "pm10_mean_ug_m3", "wind_speed_10m_max_kmh"],
        labels={"us_aqi_daily_max": "", "city_name": ""},
    )
    fig.update_traces(
        marker_line_width=0,
        marker_cornerradius=8,
        textposition="outside",
        textfont=dict(size=11, color="#475569"),
        cliponaxis=False,
        hovertemplate=(
            "<b>%{y}</b> (%{customdata[0]})<br>"
            "US AQI: <b>%{x:.1f}</b><br>"
            "PM2.5: %{customdata[1]:.1f} µg/m³ · PM10: %{customdata[2]:.1f} µg/m³<br>"
            "Angin: %{customdata[3]:.1f} km/h<extra></extra>"
        ),
    )
    max_x = float(df_sorted["us_aqi_daily_max"].max()) if not df_sorted.empty else 200.0
    fig.add_vline(x=100, line_dash="dot", line_color="rgba(238, 155, 68, 0.75)", line_width=1.2)
    fig.add_vline(x=150, line_dash="dot", line_color="rgba(225, 91, 100, 0.75)", line_width=1.2)
    styled = style_plotly(fig, height=405, showlegend=True)
    styled.update_layout(
        bargap=0.34,
        margin=dict(l=4, r=28, t=34, b=4),
        legend=dict(orientation="h", y=1.09, x=0, xanchor="left", title="", font=dict(size=11, color="#475569")),
        xaxis=dict(range=[0, max_x * 1.16], showgrid=True, gridcolor="#F1F5F9", tickfont=dict(size=11, color="#94A3B8")),
        yaxis=dict(
            showgrid=False,
            tickfont=dict(size=11.5, color="#334155"),
            categoryorder="array",
            categoryarray=city_order,
        ),
    )
    return styled


def build_asia_map(df_city: pd.DataFrame):
    """Build clean regional scatter geo map of the 18 Asian metropolitan centers."""
    df_map = df_city.copy()
    df_map["cluster_short"] = df_map["cluster_label"].map(SHORT_CLUSTER_LABELS)
    color_map = {
        "K1 · Kritis": "#E15B64",
        "K2 · Waspada": "#EE9B44",
        "K3 · Aman": "#56B490",
    }
    fig = px.scatter_geo(
        df_map,
        lat="latitude",
        lon="longitude",
        color="cluster_short",
        color_discrete_map=color_map,
        category_orders={"cluster_short": ["K1 · Kritis", "K2 · Waspada", "K3 · Aman"]},
        size="pm2_5_mean_ug_m3",
        size_max=22,
        custom_data=["city_name", "country_or_region", "us_aqi_daily_max", "pm2_5_mean_ug_m3", "wind_speed_10m_max_kmh"],
        scope="asia",
        projection="natural earth",
    )
    fig.update_traces(
        marker=dict(line=dict(width=1.8, color="#FFFFFF"), opacity=0.90, sizemin=7),
        hovertemplate=(
            "<b>%{customdata[0]}</b> (%{customdata[1]})<br>"
            "US AQI: <b>%{customdata[2]:.1f}</b> · PM2.5: %{customdata[3]:.1f} µg/m³<br>"
            "Kecepatan Angin: %{customdata[4]:.1f} km/h<extra></extra>"
        ),
    )
    fig.update_geos(
        bgcolor="rgba(0,0,0,0)",
        showland=True,
        landcolor="#E9EFF6",
        showocean=True,
        oceancolor="#F8FAFC",
        showcountries=True,
        countrycolor="#FFFFFF",
        countrywidth=0.9,
        showcoastlines=True,
        coastlinecolor="#DCE5F0",
        coastlinewidth=0.7,
        showframe=False,
        lataxis_range=[-11, 47],
        lonaxis_range=[65, 146],
    )
    styled = style_plotly(fig, height=405, showlegend=True)
    styled.update_layout(
        margin=dict(l=0, r=0, t=34, b=4),
        legend=dict(orientation="h", y=1.09, x=0, xanchor="left", title="", font=dict(size=11, color="#475569")),
    )
    return styled


def build_monthly_trend(df_clean: pd.DataFrame):
    """Build monthly US AQI trend line chart grouped by K-Means cluster."""
    df_monthly = (
        df_clean.groupby(["year_month", "cluster_label"], as_index=False)["us_aqi_daily_max"]
        .mean()
        .sort_values("year_month")
    )
    fig = px.line(
        df_monthly,
        x="year_month",
        y="us_aqi_daily_max",
        color="cluster_label",
        color_discrete_map=CLUSTER_COLORS,
        labels={"year_month": "Periode (Bulan)", "us_aqi_daily_max": "Rata-Rata US AQI"},
    )
    fig.add_hline(y=150, line_dash="dot", line_color="#E15B64", annotation_text="Ambang Tidak Sehat (150)")
    return style_plotly(fig, height=380, showlegend=True)


def last_monthly_series(df: pd.DataFrame, limit: int = 12) -> tuple[list[str], list[float]]:
    """Return last N (year_month, mean AQI) pairs for KPI sparklines."""
    s = df.groupby("year_month")["us_aqi_daily_max"].mean().sort_index().tail(limit)
    return s.index.astype(str).tolist(), s.round(1).tolist()


def build_kpi_sparkline(
    labels: list[str],
    values: list[float],
    hover_label: str,
    unit: str,
    kind: str = "spline",
) -> go.Figure:
    """Build a transparent, smooth white sparkline with informative hover popups."""
    xs = labels or ["-"]
    vals = values or [0.0]
    fig = go.Figure()
    if kind == "bar":
        fig.add_trace(
            go.Bar(
                x=xs,
                y=vals,
                marker=dict(color="rgba(255,255,255,0.75)", cornerradius=6),
                width=0.45,
                hovertemplate=f"<b>%{{x}}</b><br>{hover_label}: %{{y:,}} {unit}<extra></extra>",
            )
        )
        y_range = [0, max(vals) * 1.15 if max(vals) > 0 else 1]
    else:
        lo, hi = min(vals), max(vals)
        pad = (hi - lo) * 0.25 if hi > lo else max(hi * 0.1, 1.0)
        fig.add_trace(
            go.Scatter(
                x=xs,
                y=vals,
                mode="lines+markers",
                line=dict(color="rgba(255,255,255,0.92)", width=2.2, shape="spline", smoothing=1.15),
                marker=dict(size=6, color="rgba(255,255,255,0.0)", line=dict(width=0)),
                fill="tozeroy",
                fillcolor="rgba(255,255,255,0.16)",
                hovertemplate=f"<b>%{{x}}</b><br>{hover_label}: %{{y:.1f}} {unit}<extra></extra>",
            )
        )
        y_range = [lo - pad, hi + pad]

    fig.update_layout(
        height=54,
        margin=dict(l=0, r=0, t=4, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        hovermode="x",
        hoverlabel=dict(
            bgcolor="#18202C",
            bordercolor="rgba(255,255,255,0.22)",
            font=dict(family="Plus Jakarta Sans, sans-serif", size=12, color="#FFFFFF"),
        ),
        xaxis=dict(visible=False, fixedrange=True, type="category"),
        yaxis=dict(visible=False, fixedrange=True, range=y_range),
    )
    return fig


def render_cluster_feed_row(badge_text: str, badge_color: str, title: str, subtitle: str, metric_text: str) -> None:
    """Render a clean activity-style cluster insight row without heavy alert boxes."""
    c_badge, c_body, c_stat = st.columns([2.0, 6.0, 2.0], vertical_alignment="center")
    c_badge.badge(badge_text, color=badge_color)
    c_body.markdown(f"**{title}**  \n:gray[{subtitle}]")
    c_stat.markdown(f"`{metric_text}`")


def render_overview(df_clean: pd.DataFrame, df_city: pd.DataFrame) -> None:
    """Render main dashboard view modeled after the reference admin layout."""
    hdr_l, hdr_r = st.columns([7.2, 2.8], vertical_alignment="center")
    with hdr_l:
        st.title("Regional Asia Air Quality Observatory")
        st.caption("Analitik Spatiotemporal Kualitas Udara & Segmentasi K-Means (18 Kota Asia)")
    with hdr_r:
        with st.container(horizontal=True, horizontal_alignment="right"):
            st.badge("2023 – 2026", icon=":material/calendar_today:", color="blue")
            st.badge("18 Stasiun", icon=":material/sensors:", color="green")

    col_main, col_right = st.columns([7.6, 2.4], gap="medium")

    with col_right:
        with st.container(border=True, key="card_controls"):
            st.subheader("Kontrol Cepat")
            st.caption("Filter seluruh metrik & visualisasi")
            selected_cluster = st.selectbox(
                "Filter Klaster",
                ["Semua Klaster (18 Kota)"] + CLUSTER_ORDER,
            )
            min_y, max_y = int(df_clean["year"].min()), int(df_clean["year"].max())
            year_range = st.slider("Rentang Tahun", min_y, max_y, (min_y, max_y))
            color_mode = (
                st.segmented_control(
                    "Skema Warna Bar",
                    ["Klaster K-Means", "Standar Mutu AQI"],
                    default="Klaster K-Means",
                    width="stretch",
                )
                or "Klaster K-Means"
            )
            search_query = st.text_input("Cari Kota / Negara", placeholder="Contoh: Jakarta, India...")

            filtered_clean, filtered_city = filter_datasets(
                df_clean, df_city, selected_cluster, year_range, search_query
            )

            st.download_button(
                "Unduh Ringkasan CSV",
                data=filtered_city.to_csv(index=False).encode("utf-8"),
                file_name="ringkasan_kualitas_udara_asia.csv",
                mime="text/csv",
                width="stretch",
            )

        with st.container(border=True, key="card_status"):
            st.subheader("Status Observatorium")
            st.caption("Indikator kualitas data & cakupan aktif")
            with st.container(horizontal=True):
                st.badge(f"{len(filtered_city)}/{len(df_city)} Kota", color="blue")
                st.badge(f"{year_range[0]}–{year_range[1]}", color="gray")

            missing_pct = 1.0 - (filtered_clean.isna().mean().mean() if not filtered_clean.empty else 0.0)
            l1, r1 = st.columns([7, 3])
            l1.caption("Kelengkapan Data")
            r1.markdown(f"**{missing_pct * 100:.0f}%**")
            st.progress(float(missing_pct))

            safe_ratio = (
                (filtered_city["us_aqi_daily_max"] < 150).mean() if not filtered_city.empty else 0.0
            )
            l2, r2 = st.columns([7, 3])
            l2.caption("Kota < 150 AQI")
            r2.markdown(f"**{safe_ratio * 100:.0f}%**")
            st.progress(float(safe_ratio))

            l3, r3 = st.columns([7, 3])
            l3.caption("Silhouette K-Means")
            r3.markdown("**0.27**")
            st.progress(0.27)

    with col_main:
        if filtered_clean.empty or filtered_city.empty:
            st.warning("Tidak ada data yang cocok dengan filter yang dipilih.")
            return

        avg_x, avg_y = last_monthly_series(filtered_clean)
        top_city = filtered_city.sort_values("us_aqi_daily_max", ascending=False).iloc[0]
        best_city = filtered_city.sort_values("us_aqi_daily_max", ascending=True).iloc[0]

        top_x, top_y = last_monthly_series(filtered_clean[filtered_clean["city_name"] == top_city["city_name"]])
        best_x, best_y = last_monthly_series(filtered_clean[filtered_clean["city_name"] == best_city["city_name"]])
        yearly_s = filtered_clean.groupby("year").size().sort_index()
        yr_x = [f"Tahun {y}" for y in yearly_s.index.tolist()]
        yr_y = yearly_s.tolist()

        with st.container(key="kpi_row"):
            k1, k2, k3, k4 = st.columns(4, gap="small")
            avg_aqi = filtered_clean["us_aqi_daily_max"].mean()
            spark_cfg = {"displayModeBar": False}

            with k1:
                with st.container(border=True, key="kpi_1"):
                    st.metric(
                        "Rata-Rata US AQI",
                        f"{avg_aqi:.1f}",
                        delta=f"{avg_aqi - 50:+.1f} vs WHO",
                        delta_color="off",
                        delta_arrow="off",
                    )
                    st.plotly_chart(
                        build_kpi_sparkline(avg_x, avg_y, "Rata-Rata", "US AQI", "spline"),
                        width="stretch",
                        theme=None,
                        config=spark_cfg,
                    )

            with k2:
                with st.container(border=True, key="kpi_2"):
                    st.metric(
                        "Konsentrasi Tertinggi",
                        top_city["city_name"],
                        delta=f"{top_city['us_aqi_daily_max']:.1f} AQI",
                        delta_color="off",
                        delta_arrow="off",
                    )
                    st.plotly_chart(
                        build_kpi_sparkline(top_x, top_y, top_city["city_name"], "US AQI", "spline"),
                        width="stretch",
                        theme=None,
                        config=spark_cfg,
                    )

            with k3:
                with st.container(border=True, key="kpi_3"):
                    st.metric(
                        "Kualitas Udara Terbaik",
                        best_city["city_name"],
                        delta=f"{best_city['us_aqi_daily_max']:.1f} AQI",
                        delta_color="off",
                        delta_arrow="off",
                    )
                    st.plotly_chart(
                        build_kpi_sparkline(best_x, best_y, best_city["city_name"], "US AQI", "spline"),
                        width="stretch",
                        theme=None,
                        config=spark_cfg,
                    )

            with k4:
                with st.container(border=True, key="kpi_4"):
                    st.metric(
                        "Hari Observasi",
                        f"{len(filtered_clean):,}",
                        delta=f"{len(filtered_city)} Kota Aktif",
                        delta_color="off",
                        delta_arrow="off",
                    )
                    st.plotly_chart(
                        build_kpi_sparkline(yr_x, yr_y, "Observasi", "hari", "bar"),
                        width="stretch",
                        theme=None,
                        config=spark_cfg,
                    )

        c_bar, c_map = st.columns([1.05, 1.0], gap="medium")
        chart_cfg = {"displayModeBar": False}
        with c_bar:
            with st.container(border=True, key="card_bar", height=535):
                st.subheader("Perbandingan Kualitas Udara Kota")
                st.caption("Rata-rata US AQI vs batas 100 (Waspada) & 150 (Kritis)")
                st.plotly_chart(build_city_bar(filtered_city, color_mode), width="stretch", theme=None, config=chart_cfg)

        with c_map:
            with st.container(border=True, key="card_map", height=535):
                st.subheader("Sebaran Regional Kota Asia")
                st.caption("Ukuran titik merepresentasikan konsentrasi PM2.5 (µg/m³)")
                st.plotly_chart(build_asia_map(filtered_city), width="stretch", theme=None, config=chart_cfg)

        c_notes, c_table = st.columns([1.0, 1.15], gap="medium")
        with c_notes:
            with st.container(border=True, key="card_notes", height=370):
                st.subheader("Temuan Segmentasi K-Means")
                st.caption("Ringkasan 3 rezim atmosfer hasil pengelompokan")
                feed_meta = [
                    ("Klaster 1: Risiko Kritis", "Klaster 1", "red", "Rezim Polusi Kritis", "New Delhi, Beijing, Jakarta — beban PM2.5 tinggi & angin lambat."),
                    ("Klaster 2: Risiko Sedang (Waspada)", "Klaster 2", "orange", "Rezim Tropis & Hujan", "Asia Selatan & Tenggara — pencucian alami presipitasi."),
                    ("Klaster 3: Relatif Aman", "Klaster 3", "green", "Rezim Sirkulasi Maritim", "Pesisir Asia Timur — dispersi angin oseanik terkuat."),
                ]
                for idx, (c_full, c_short, b_col, title, desc) in enumerate(feed_meta):
                    sub_f = filtered_city[filtered_city["cluster_label"] == c_full]
                    val_txt = f"{sub_f['us_aqi_daily_max'].mean():.1f} AQI" if not sub_f.empty else "—"
                    render_cluster_feed_row(c_short, b_col, title, desc, val_txt)
                    if idx < len(feed_meta) - 1:
                        st.divider()

        with c_table:
            with st.container(border=True, key="card_table", height=370):
                st.subheader("Peringkat Kota Terfilter")
                st.caption("Diurutkan berdasarkan rata-rata US AQI tertinggi")
                short_cluster = {
                    "Klaster 1: Risiko Kritis": "K1 · Kritis",
                    "Klaster 2: Risiko Sedang (Waspada)": "K2 · Waspada",
                    "Klaster 3: Relatif Aman": "K3 · Aman",
                }
                df_tbl = filtered_city[
                    [
                        "city_name",
                        "country_or_region",
                        "cluster_label",
                        "us_aqi_daily_max",
                        "pm2_5_mean_ug_m3",
                        "wind_speed_10m_max_kmh",
                    ]
                ].sort_values("us_aqi_daily_max", ascending=False).copy()
                df_tbl["cluster_label"] = df_tbl["cluster_label"].map(short_cluster).fillna(df_tbl["cluster_label"])
                st.dataframe(
                    df_tbl,
                    hide_index=True,
                    width="stretch",
                    height=252,
                    column_config={
                        "city_name": "Kota",
                        "country_or_region": "Negara",
                        "cluster_label": "Klaster",
                        "us_aqi_daily_max": st.column_config.ProgressColumn(
                            "US AQI", format="%.1f", min_value=0, max_value=220
                        ),
                        "pm2_5_mean_ug_m3": st.column_config.NumberColumn("PM2.5", format="%.1f"),
                        "wind_speed_10m_max_kmh": st.column_config.NumberColumn("Angin", format="%.1f"),
                    },
                )


def render_analysis(df_clean: pd.DataFrame, df_city: pd.DataFrame) -> None:
    """Render full-width charts for trends, data distributions, and correlations."""
    st.title("Analisis Tren, Distribusi & Dispersi")
    st.caption("Tampilan grafik beresolusi lebar untuk eksplorasi mendalam dan dokumentasi laporan")

    f1, f2 = st.columns([4, 3])
    selected_cluster = f1.selectbox("Filter Klaster", ["Semua Klaster (18 Kota)"] + CLUSTER_ORDER, key="ana_c")
    min_y, max_y = int(df_clean["year"].min()), int(df_clean["year"].max())
    year_range = f2.slider("Rentang Tahun", min_y, max_y, (min_y, max_y), key="ana_y")

    filtered_clean, filtered_city = filter_datasets(df_clean, df_city, selected_cluster, year_range)
    if filtered_clean.empty:
        st.warning("Data kosong untuk kombinasi filter ini.")
        return

    with st.container(border=True, key="card_ana_trend"):
        st.subheader("1. Tren Musiman Bulanan US AQI (2023–2026)")
        st.caption("Fluktuasi siklikal: lonjakan episode musim dingin (Q4–Q1) dan penurunan saat musim hujan")
        st.plotly_chart(build_monthly_trend(filtered_clean), width="stretch")

    d1, d2 = st.columns(2, gap="medium")
    with d1:
        with st.container(border=True, key="card_ana_box"):
            st.subheader("2. Distribusi Harian US AQI per Klaster")
            st.caption("Box plot menampilkan median, rentang antar-kuartil (IQR), dan episode ekstrem")
            fig_box = px.box(
                filtered_clean,
                x="cluster_label",
                y="us_aqi_daily_max",
                color="cluster_label",
                color_discrete_map=CLUSTER_COLORS,
                labels={"cluster_label": "", "us_aqi_daily_max": "US AQI Harian"},
            )
            st.plotly_chart(style_plotly(fig_box, height=360), width="stretch")

    with d2:
        with st.container(border=True, key="card_ana_hist"):
            st.subheader("3. Distribusi Kategori Kualitas Udara")
            st.caption("Frekuensi hari observasi berdasarkan standar kategori US AQI")
            fig_hist = px.histogram(
                filtered_clean,
                x="aqi_category",
                color="cluster_label",
                barmode="group",
                color_discrete_map=CLUSTER_COLORS,
                labels={"aqi_category": "Kategori AQI", "count": "Jumlah Hari"},
            )
            st.plotly_chart(style_plotly(fig_hist, height=360, showlegend=True), width="stretch")

    s1, s2 = st.columns(2, gap="medium")
    highlight_cities = {"New Delhi", "Beijing", "Jakarta", "Singapore", "Tokyo"}
    filtered_city["label_kota"] = filtered_city["city_name"].where(
        filtered_city["city_name"].isin(highlight_cities), ""
    )

    with s1:
        with st.container(border=True, key="card_ana_scat"):
            st.subheader("4. Segmentasi Klaster: PM2.5 vs US AQI")
            st.caption("Ukuran lingkaran menunjukkan rata-rata konsentrasi PM10 (µg/m³)")
            fig_scat = px.scatter(
                filtered_city,
                x="pm2_5_mean_ug_m3",
                y="us_aqi_daily_max",
                color="cluster_label",
                color_discrete_map=CLUSTER_COLORS,
                size="pm10_mean_ug_m3",
                text="label_kota",
                hover_name="city_name",
                labels={"pm2_5_mean_ug_m3": "PM2.5 (µg/m³)", "us_aqi_daily_max": "US AQI"},
            )
            fig_scat.update_traces(textposition="top center")
            st.plotly_chart(style_plotly(fig_scat, height=360), width="stretch")

    with s2:
        with st.container(border=True, key="card_ana_wind"):
            st.subheader("5. Dispersi Meteorologi: Kecepatan Angin vs US AQI")
            st.caption("Korelasi negatif (r ≈ -0.25): sirkulasi angin lebih cepat membantu dispersi polutan")
            fig_wind = px.scatter(
                filtered_city,
                x="wind_speed_10m_max_kmh",
                y="us_aqi_daily_max",
                color="cluster_label",
                color_discrete_map=CLUSTER_COLORS,
                text="label_kota",
                hover_name="city_name",
                labels={"wind_speed_10m_max_kmh": "Kecepatan Angin Maks (km/h)", "us_aqi_daily_max": "US AQI"},
            )
            fig_wind.update_traces(textposition="top right")
            st.plotly_chart(style_plotly(fig_wind, height=360), width="stretch")


def render_data_and_recommendations(df_city: pd.DataFrame) -> None:
    """Render cluster profile table, data-driven recommendations, and full city explorer."""
    hdr_l, hdr_r = st.columns([7.5, 2.5], vertical_alignment="center")
    with hdr_l:
        st.title("Profil Klaster, Rekomendasi & Data")
        st.caption("Ringkasan statistik hasil K-Means (k = 3) beserta simulator & rekomendasi kebijakan berbasis data")
    with hdr_r:
        b1, b2 = st.columns(2)
        b1.badge("K-Means k = 3", icon=":material/hub:", color="blue")
        b2.badge("Silhouette 0.27", icon=":material/analytics:", color="green")

    cluster_summary = (
        df_city.groupby("cluster_label", as_index=False)
        .agg(
            jumlah_kota=("city_name", "count"),
            us_aqi_daily_max=("us_aqi_daily_max", "mean"),
            pm2_5_mean_ug_m3=("pm2_5_mean_ug_m3", "mean"),
            pm10_mean_ug_m3=("pm10_mean_ug_m3", "mean"),
            nitrogen_dioxide_mean_ug_m3=("nitrogen_dioxide_mean_ug_m3", "mean"),
            ozone_mean_ug_m3=("ozone_mean_ug_m3", "mean"),
            wind_speed_10m_max_kmh=("wind_speed_10m_max_kmh", "mean"),
            precipitation_sum_mm=("precipitation_sum_mm", "mean"),
        )
        .round(2)
    )

    with st.container(border=True, key="card_data_profile"):
        p_l, p_r = st.columns([7.5, 2.5], vertical_alignment="center")
        with p_l:
            st.subheader("Profil Karakteristik Klaster K-Means")
            st.caption("Perbandingan rata-rata polutan dan parameter meteorologi antar 3 rezim atmosfer")
        p_r.badge("3 Klaster Tervalidasi", color="blue")

        st.dataframe(
            cluster_summary,
            hide_index=True,
            width="stretch",
            column_config={
                "cluster_label": "Klaster",
                "jumlah_kota": st.column_config.NumberColumn("Kota", format="%d"),
                "us_aqi_daily_max": st.column_config.ProgressColumn(
                    "Rata-Rata US AQI", format="%.1f", min_value=0, max_value=220
                ),
                "pm2_5_mean_ug_m3": st.column_config.NumberColumn("PM2.5 (µg/m³)", format="%.1f"),
                "pm10_mean_ug_m3": st.column_config.NumberColumn("PM10 (µg/m³)", format="%.1f"),
                "nitrogen_dioxide_mean_ug_m3": st.column_config.NumberColumn("NO2 (µg/m³)", format="%.1f"),
                "ozone_mean_ug_m3": st.column_config.NumberColumn("O3 (µg/m³)", format="%.1f"),
                "wind_speed_10m_max_kmh": st.column_config.NumberColumn("Angin (km/h)", format="%.1f"),
                "precipitation_sum_mm": st.column_config.NumberColumn("Hujan (mm)", format="%.1f"),
            },
        )

    st.subheader("Rekomendasi Keputusan Berbasis Data")
    st.caption("Strategi intervensi spesifik tiap rezim atmosfer beserta simulator target penurunan emisi kota")

    rec_specs = [
        (
            "card_rec_1",
            "Klaster 1: Risiko Kritis",
            "Klaster 1 — Risiko Kritis",
            "red",
            "Kontrol Darurat & Inversi Termal",
            "- Aktifkan **peringatan dini episode Q4–Q1** saat inversi suhu menahan partikulat.\n"
            "- Batasi emisi transportasi & industri berat ketika ambang **AQI > 150**.\n"
            "- Perluas koridor vegetasi & zona rendah emisi perkotaan.",
        ),
        (
            "card_rec_2",
            "Klaster 2: Risiko Sedang (Waspada)",
            "Klaster 2 — Risiko Sedang",
            "orange",
            "Mitigasi Kemarau & Prekursor Gas",
            "- Perkuat kontrol polutan saat **musim kemarau** ketika pencucian hujan menurun.\n"
            "- Perketat uji emisi kendaraan untuk menekan **NO2** dan ozon permukaan (**O3**).\n"
            "- Integrasikan sensor real-time ke sistem informasi kesehatan publik.",
        ),
        (
            "card_rec_3",
            "Klaster 3: Relatif Aman",
            "Klaster 3 — Relatif Aman",
            "green",
            "Jaga Sirkulasi Maritim & Benchmark",
            "- Pertahankan tata ruang pesisir agar jalur **angin maritim** tetap terbuka.\n"
            "- Lanjutkan transisi armada transportasi publik berbasis energi bersih.\n"
            "- Jadikan tolok ukur (*benchmark*) kebijakan kualitas udara regional.",
        ),
    ]

    cols_rec = st.columns(3, gap="medium")
    for col, (card_key, c_label, badge_lbl, b_color, focus_title, bullets) in zip(cols_rec, rec_specs):
        sub_c = df_city[df_city["cluster_label"] == c_label]
        mean_aqi = sub_c["us_aqi_daily_max"].mean() if not sub_c.empty else 0.0
        cities_str = ", ".join(sub_c.sort_values("us_aqi_daily_max", ascending=False)["city_name"].tolist())
        with col:
            with st.container(border=True, key=card_key, height=325):
                top_l, top_r = st.columns([6.8, 3.2], vertical_alignment="center")
                top_l.badge(badge_lbl, color=b_color)
                top_r.markdown(f"**{mean_aqi:.1f} AQI**")
                st.markdown(f"**{focus_title}**")
                st.markdown(bullets)
                st.caption(f"Kota ({len(sub_c)}): {cities_str}")

    with st.container(border=True, key="card_rec_sim"):
        st.subheader("Simulator Dampak Intervensi Kota")
        st.caption("Uji proyeksi penurunan US AQI jika beban partikulat halus (PM2.5) kota berhasil ditekan")
        sim_l, sim_r = st.columns([4, 6], vertical_alignment="center")
        ordered_cities = df_city.sort_values("us_aqi_daily_max", ascending=False)["city_name"].tolist()
        target_city = sim_l.selectbox("Pilih Kota Target", ordered_cities)
        reduction_pct = sim_r.slider("Target Penurunan Emisi PM2.5 (%)", 5, 60, 25, step=5)

        row = df_city[df_city["city_name"] == target_city].iloc[0]
        cur_aqi = float(row["us_aqi_daily_max"])
        cur_pm25 = float(row["pm2_5_mean_ug_m3"])
        # Linear sensitivity approximation tied to PM2.5 share of particulate burden
        proj_pm25 = cur_pm25 * (1.0 - reduction_pct / 100.0)
        proj_aqi = max(25.0, cur_aqi * (1.0 - (reduction_pct / 100.0) * 0.85))
        aqi_delta = proj_aqi - cur_aqi

        m1, m2, m3 = st.columns(3, gap="medium")
        m1.metric(
            "US AQI Saat Ini",
            f"{cur_aqi:.1f}",
            delta=row["cluster_label"].split(":")[0],
            delta_color="off",
            delta_arrow="off",
        )
        m2.metric(
            "Proyeksi US AQI",
            f"{proj_aqi:.1f}",
            delta=f"{aqi_delta:+.1f} AQI",
            delta_color="inverse",
        )
        m3.metric(
            "Proyeksi PM2.5",
            f"{proj_pm25:.1f} µg/m³",
            delta=f"-{reduction_pct}% emisi",
            delta_color="inverse",
        )

        safety_score = min(1.0, max(0.0, 100.0 / proj_aqi))
        status_txt, status_col = (
            ("Sedang / Baik (< 100 AQI)", "green")
            if proj_aqi < 100
            else ("Waspada (< 150 AQI)", "orange")
            if proj_aqi < 150
            else ("Tidak Sehat (≥ 150 AQI)", "red")
        )
        s_l, s_r = st.columns([7.5, 2.5], vertical_alignment="center")
        s_l.caption(
            f"Progres {target_city} menuju zona aman · Angin {row['wind_speed_10m_max_kmh']:.1f} km/h · Hujan {row['precipitation_sum_mm']:.1f} mm"
        )
        s_r.badge(status_txt, color=status_col)
        st.progress(float(safety_score))

    with st.container(border=True, key="card_data_table"):
        h_l, h_m, h_r = st.columns([4.2, 3.3, 2.5], vertical_alignment="center")
        with h_l:
            st.subheader("Eksplorasi Data Agregat 18 Kota")
            st.caption("Metrik rata-rata harian seluruh kota observasi (2023–2026)")
        cluster_pill = h_m.pills(
            "Filter Klaster",
            ["Semua", "Klaster 1", "Klaster 2", "Klaster 3"],
            default="Semua",
            label_visibility="collapsed",
        )
        q = h_r.text_input("Cari kota atau negara", placeholder="Cari kota / negara...", label_visibility="collapsed")
        df_view = df_city.sort_values("us_aqi_daily_max", ascending=False)
        if cluster_pill and cluster_pill != "Semua":
            df_view = df_view[df_view["cluster_label"].str.startswith(cluster_pill)]
        if q:
            df_view = df_view[
                df_view["city_name"].str.contains(q, case=False, na=False)
                | df_view["country_or_region"].str.contains(q, case=False, na=False)
            ]

        st.dataframe(
            df_view[
                [
                    "city_name",
                    "country_or_region",
                    "cluster_label",
                    "us_aqi_daily_max",
                    "pm2_5_mean_ug_m3",
                    "pm10_mean_ug_m3",
                    "nitrogen_dioxide_mean_ug_m3",
                    "ozone_mean_ug_m3",
                    "temperature_2m_mean_c",
                    "wind_speed_10m_max_kmh",
                    "precipitation_sum_mm",
                ]
            ],
            hide_index=True,
            width="stretch",
            column_config={
                "city_name": "Kota",
                "country_or_region": "Negara",
                "cluster_label": "Klaster",
                "us_aqi_daily_max": st.column_config.ProgressColumn(
                    "US AQI", format="%.1f", min_value=0, max_value=220
                ),
                "pm2_5_mean_ug_m3": st.column_config.NumberColumn("PM2.5", format="%.1f"),
                "pm10_mean_ug_m3": st.column_config.NumberColumn("PM10", format="%.1f"),
                "nitrogen_dioxide_mean_ug_m3": st.column_config.NumberColumn("NO2", format="%.1f"),
                "ozone_mean_ug_m3": st.column_config.NumberColumn("O3", format="%.1f"),
                "temperature_2m_mean_c": st.column_config.NumberColumn("Suhu (°C)", format="%.1f"),
                "wind_speed_10m_max_kmh": st.column_config.NumberColumn("Angin (km/h)", format="%.1f"),
                "precipitation_sum_mm": st.column_config.NumberColumn("Hujan (mm)", format="%.1f"),
            },
        )
        f_l, f_r = st.columns([7, 3], vertical_alignment="center")
        f_l.caption(f"Menampilkan **{len(df_view)}** dari **{len(df_city)}** kota metropolitan Asia")
        f_r.download_button(
            "Unduh Dataset Hasil Klastering (CSV)",
            data=df_view.to_csv(index=False).encode("utf-8"),
            file_name="hasil_clustering_kota_asia_filtered.csv",
            mime="text/csv",
            width="stretch",
        )


def main() -> None:
    inject_theme_styles()
    df_clean, df_city = load_data()

    with st.sidebar:
        st.title("🌏 AtmosphereIQ")
        st.caption("Regional Asia Air Quality Observatory")
        st.divider()
        page = st.radio(
            "Navigasi",
            ["Overview", "Analisis & Distribusi", "Data & Rekomendasi"],
            label_visibility="collapsed",
        )
        st.divider()
        st.markdown("**Cakupan Dataset**")
        st.caption("• 18 Kota Metropolitan Asia\n• Periode: 2023 – 2026\n• K-Means Clustering (k = 3)\n• 0 Missing Values")

    if page == "Overview":
        render_overview(df_clean, df_city)
    elif page == "Analisis & Distribusi":
        render_analysis(df_clean, df_city)
    else:
        render_data_and_recommendations(df_city)


if __name__ == "__main__":
    main()