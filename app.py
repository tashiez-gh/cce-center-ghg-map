
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# CCE Center – Thailand GHG Emissions Interactive Mock Website
# Streamlit app with mock GHG data for pitch deck / prototype
# ============================================================

st.set_page_config(
    page_title="CCE Center – Thailand GHG Emissions Map",
    page_icon="🌏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
    .main {
        background-color: #f6f8fb;
    }
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 1rem;
    }
    .title-wrap {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 12px 16px;
        background: #ffffff;
        border-radius: 18px;
        border: 1px solid #e6edf5;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        margin-bottom: 14px;
    }
    .logo-circle {
        width: 54px;
        height: 54px;
        border-radius: 16px;
        background: linear-gradient(135deg, #0f766e, #22c55e);
        color: white;
        font-weight: 800;
        font-size: 18px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .title-text h1 {
        margin: 0;
        font-size: 30px;
        color: #0f172a;
        font-weight: 800;
        line-height: 1.15;
    }
    .title-text p {
        margin: 2px 0 0 0;
        color: #64748b;
        font-size: 14px;
    }
    .metric-card {
        background: #ffffff;
        border: 1px solid #e6edf5;
        border-radius: 18px;
        padding: 18px 18px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        min-height: 116px;
    }
    .metric-label {
        color: #64748b;
        font-size: 13px;
        font-weight: 650;
        margin-bottom: 8px;
    }
    .metric-value {
        color: #0f172a;
        font-size: 30px;
        font-weight: 850;
        line-height: 1.1;
    }
    .metric-sub {
        color: #64748b;
        font-size: 12px;
        margin-top: 4px;
    }
    .metric-green {
        color: #047857;
    }
    .metric-red {
        color: #dc2626;
    }
    .section-card {
        background: #ffffff;
        border: 1px solid #e6edf5;
        border-radius: 18px;
        padding: 14px 16px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        margin-bottom: 14px;
    }
    .mini-title {
        font-weight: 800;
        font-size: 16px;
        color: #0f172a;
        margin-bottom: 8px;
    }
    .note {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        color: #1e3a8a;
        padding: 10px 14px;
        border-radius: 14px;
        font-size: 13px;
        margin-top: 10px;
    }
    .popup-card {
        background: #ffffff;
        border: 1px solid #e6edf5;
        border-radius: 18px;
        padding: 16px 18px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.07);
    }
    .popup-title {
        font-size: 20px;
        font-weight: 850;
        color: #0f172a;
        margin-bottom: 10px;
    }
    .small-muted {
        color: #64748b;
        font-size: 13px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border-radius: 999px;
        border: 1px solid #e2e8f0;
        padding: 6px 16px;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Mock data
# -----------------------------
@st.cache_data
def make_mock_data():
    base = [
        ("Rayong", 12.6814, 101.2816, "East", "Energy", 28.6, 4.8),
        ("Bangkok", 13.7563, 100.5018, "Central", "Transport", 24.3, 1.7),
        ("Chonburi", 13.3611, 100.9847, "East", "Industry", 20.1, 3.2),
        ("Samut Prakan", 13.5991, 100.5998, "Central", "Industry", 16.7, -0.5),
        ("Nakhon Ratchasima", 14.9799, 102.0977, "Northeast", "Energy", 12.4, 2.1),
        ("Chiang Mai", 18.7883, 98.9853, "North", "Agriculture", 9.8, 1.3),
        ("Khon Kaen", 16.4322, 102.8236, "Northeast", "Agriculture", 8.9, 2.6),
        ("Songkhla", 7.1898, 100.5951, "South", "Transport", 8.2, 1.1),
        ("Phuket", 7.8804, 98.3923, "South", "Transport", 6.9, 5.3),
        ("Surat Thani", 9.1382, 99.3215, "South", "Waste", 6.1, 0.8),
        ("Ubon Ratchathani", 15.2287, 104.8564, "Northeast", "Agriculture", 5.7, 1.9),
        ("Nakhon Sawan", 15.7047, 100.1372, "Central", "Energy", 5.2, 0.9),
        ("Ratchaburi", 13.5283, 99.8134, "West", "Energy", 4.8, -0.3),
        ("Tak", 16.8839, 99.1258, "West", "LULUCF", 3.4, -1.1),
        ("Nan", 18.7756, 100.7730, "North", "LULUCF", 2.6, -0.7),
        ("Trat", 12.2428, 102.5175, "East", "LULUCF", 2.2, 0.4),
        ("Phetchaburi", 13.1112, 99.9398, "West", "Waste", 3.1, 1.2),
        ("Ayutthaya", 14.3532, 100.5689, "Central", "Industry", 7.4, 2.4),
        ("Lampang", 18.2888, 99.4909, "North", "Energy", 6.5, 0.6),
        ("Prachuap Khiri Khan", 11.8124, 99.7973, "West", "Transport", 4.5, 1.0),
    ]
    df = pd.DataFrame(base, columns=[
        "province", "lat", "lon", "region", "dominant_sector", "emissions_mtco2e", "yoy_change"
    ])

    def level(v):
        if v >= 20:
            return "Very High"
        if v >= 10:
            return "High"
        if v >= 5:
            return "Moderate"
        if v >= 3:
            return "Low"
        return "Very Low"

    df["emission_level"] = df["emissions_mtco2e"].apply(level)
    df["share_pct"] = (df["emissions_mtco2e"] / df["emissions_mtco2e"].sum() * 100).round(1)

    # Mock facilities
    facilities = pd.DataFrame({
        "facility": [
            "Eastern Energy Complex", "Bangkok Transport Hub", "Chonburi Industrial Estate",
            "Rayong Refinery Cluster", "Samut Prakan Manufacturing Zone", "Korat Power Plant",
            "Ayutthaya Industrial Park", "Songkhla Port Logistics"
        ],
        "lat": [12.72, 13.75, 13.30, 12.66, 13.58, 15.02, 14.33, 7.20],
        "lon": [101.15, 100.53, 101.05, 101.29, 100.62, 102.08, 100.56, 100.58],
        "type": ["Energy", "Transport", "Industry", "Energy", "Industry", "Energy", "Industry", "Transport"],
        "emission_mtco2e": [9.4, 7.8, 6.7, 11.5, 5.9, 4.8, 4.2, 3.2]
    })

    renewables = pd.DataFrame({
        "project": ["Solar Farm A", "Wind Farm B", "Biomass C", "Solar Rooftop Cluster", "Wind Coastal Project"],
        "lat": [15.1, 11.7, 16.4, 13.8, 7.6],
        "lon": [102.3, 99.8, 102.7, 100.6, 100.4],
        "type": ["Solar", "Wind", "Biomass", "Solar", "Wind"],
        "capacity_mw": [120, 90, 45, 60, 75]
    })

    forest = pd.DataFrame({
        "area": ["Northern Forest Sink", "Western Forest Corridor", "Eastern Mangrove Sink", "Southern Forest Sink"],
        "lat": [18.7, 16.4, 12.3, 8.5],
        "lon": [99.3, 98.8, 102.0, 99.4],
        "carbon_sink_tco2e_ha": [8.5, 7.3, 6.1, 7.8]
    })

    years = list(range(2019, 2026))
    trend = pd.DataFrame({
        "year": years,
        "emissions_mtco2e": [245, 255, 265, 276, 288, 305, 312]
    })

    sector = pd.DataFrame({
        "sector": ["Energy", "Transport", "Industry", "Agriculture", "Waste", "LULUCF"],
        "emissions_mtco2e": [128.0, 65.5, 59.3, 28.1, 15.1, 15.0]
    })
    sector["share_pct"] = (sector["emissions_mtco2e"] / sector["emissions_mtco2e"].sum() * 100).round(1)

    return df, facilities, renewables, forest, trend, sector


province_df, facility_df, renewable_df, forest_df, trend_df, sector_df = make_mock_data()


# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div class="title-wrap">
    <div class="logo-circle">CCE</div>
    <div class="title-text">
        <h1>CCE Center – Thailand GHG Emissions Map</h1>
        <p>Interactive mock website for pitch deck • Greenhouse gas emissions monitoring and climate intelligence platform</p>
    </div>
</div>
""", unsafe_allow_html=True)


# -----------------------------
# Sidebar filters
# -----------------------------
with st.sidebar:
    st.markdown("## 🧭 Map Controls & Layers")

    selected_year = st.select_slider("Year", options=list(range(2019, 2026)), value=2025)
    selected_sector = st.multiselect(
        "Sector",
        ["Energy", "Transport", "Industry", "Agriculture", "Waste", "LULUCF"],
        default=["Energy", "Transport", "Industry", "Agriculture", "Waste", "LULUCF"]
    )
    selected_region = st.multiselect(
        "Region",
        sorted(province_df["region"].unique()),
        default=sorted(province_df["region"].unique())
    )
    gas_type = st.selectbox("Gas Type", ["All Gases", "CO₂", "CH₄", "N₂O", "F-gases"], index=0)

    st.markdown("---")
    st.markdown("### Layers")
    show_provinces = st.checkbox("Provincial Emissions", value=True)
    show_facilities = st.checkbox("Industrial Facilities / Hotspots", value=True)
    show_renewables = st.checkbox("Renewable Projects", value=True)
    show_forest = st.checkbox("Forest Carbon Sink", value=True)
    show_transport = st.checkbox("Transport Corridors", value=False)
    show_air = st.checkbox("Air Quality Overlay", value=False)

    st.markdown("---")
    st.markdown("### Map Tools")
    st.caption("Prototype tools shown as UI controls for pitch deck.")
    tool = st.radio(
        "Active tool",
        ["Search", "Identify", "Measure", "Draw", "Export"],
        horizontal=True
    )

    st.markdown("---")
    st.markdown("### Province Detail")
    selected_province = st.selectbox(
        "Select province for detail popup",
        province_df.sort_values("emissions_mtco2e", ascending=False)["province"].tolist()
    )


# -----------------------------
# Filter data
# -----------------------------
filtered = province_df[
    province_df["dominant_sector"].isin(selected_sector)
    & province_df["region"].isin(selected_region)
].copy()

# Mock yearly adjustment to make slider meaningful
year_factor = 1 + ((selected_year - 2025) * 0.025)
filtered["emissions_display"] = (filtered["emissions_mtco2e"] * year_factor).round(2)
trend_view = trend_df[trend_df["year"] <= selected_year].copy()

selected_row = province_df[province_df["province"] == selected_province].iloc[0]


# -----------------------------
# KPI row
# -----------------------------
total_emissions = 312 * (1 + ((selected_year - 2025) * 0.025))
highest_sector = sector_df.sort_values("emissions_mtco2e", ascending=False).iloc[0]
highest_province = province_df.sort_values("emissions_mtco2e", ascending=False).iloc[0]

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">🌍 Total GHG Emissions</div>
        <div class="metric-value">{total_emissions:.0f}</div>
        <div class="metric-sub">MtCO₂e • selected year {selected_year}</div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">📈 YoY Change</div>
        <div class="metric-value metric-green">+2.4%</div>
        <div class="metric-sub">Compared with previous year</div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">⚡ Highest Sector</div>
        <div class="metric-value">{highest_sector['sector']}</div>
        <div class="metric-sub">{highest_sector['share_pct']}% of national emissions</div>
    </div>
    """, unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">📍 Highest Province</div>
        <div class="metric-value metric-red">{highest_province['province']}</div>
        <div class="metric-sub">{highest_province['emissions_mtco2e']:.1f} MtCO₂e</div>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------
# Main layout
# -----------------------------
map_col, right_col = st.columns([1.35, 1.0], gap="large")

with map_col:
    st.markdown('<div class="section-card"><div class="mini-title">Interactive Map</div>', unsafe_allow_html=True)

    fig = go.Figure()

    # Provincial emission bubbles
    if show_provinces and not filtered.empty:
        fig.add_trace(go.Scattermapbox(
            lat=filtered["lat"],
            lon=filtered["lon"],
            mode="markers",
            marker=dict(
                size=np.clip(filtered["emissions_display"] * 2.2, 8, 56),
                color=filtered["emissions_display"],
                colorscale=[
                    [0, "#169b62"],
                    [0.25, "#8fd35f"],
                    [0.5, "#f7d154"],
                    [0.75, "#f97316"],
                    [1, "#dc2626"]
                ],
                showscale=True,
                colorbar=dict(
                    title="MtCO₂e",
                    x=0.99,
                    thickness=12
                ),
                opacity=0.82
            ),
            text=filtered["province"],
            customdata=np.stack([
                filtered["dominant_sector"],
                filtered["yoy_change"],
                filtered["emission_level"],
                filtered["share_pct"]
            ], axis=-1),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "GHG emissions: %{marker.color:.2f} MtCO₂e<br>"
                "Dominant sector: %{customdata[0]}<br>"
                "YoY change: %{customdata[1]:+.1f}%<br>"
                "Emission level: %{customdata[2]}<br>"
                "National share: %{customdata[3]:.1f}%"
                "<extra></extra>"
            ),
            name="Provincial emissions"
        ))

    # Facilities
    if show_facilities:
        fig.add_trace(go.Scattermapbox(
            lat=facility_df["lat"],
            lon=facility_df["lon"],
            mode="markers",
            marker=dict(size=13, color="#111827", opacity=0.88),
            text=facility_df["facility"],
            customdata=np.stack([facility_df["type"], facility_df["emission_mtco2e"]], axis=-1),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Type: %{customdata[0]}<br>"
                "Mock facility emission: %{customdata[1]:.1f} MtCO₂e"
                "<extra></extra>"
            ),
            name="Industrial facilities"
        ))

    # Renewables
    if show_renewables:
        fig.add_trace(go.Scattermapbox(
            lat=renewable_df["lat"],
            lon=renewable_df["lon"],
            mode="markers",
            marker=dict(size=14, color="#16a34a", symbol="circle", opacity=0.9),
            text=renewable_df["project"],
            customdata=np.stack([renewable_df["type"], renewable_df["capacity_mw"]], axis=-1),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Type: %{customdata[0]}<br>"
                "Capacity: %{customdata[1]} MW"
                "<extra></extra>"
            ),
            name="Renewable projects"
        ))

    # Forest carbon sink
    if show_forest:
        fig.add_trace(go.Scattermapbox(
            lat=forest_df["lat"],
            lon=forest_df["lon"],
            mode="markers",
            marker=dict(size=18, color="#047857", opacity=0.65),
            text=forest_df["area"],
            customdata=forest_df["carbon_sink_tco2e_ha"],
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Carbon sink: %{customdata:.1f} tCO₂e/ha"
                "<extra></extra>"
            ),
            name="Forest carbon sink"
        ))

    # Transport corridor mock lines
    if show_transport:
        routes = [
            ([13.75, 13.36, 12.68], [100.50, 100.98, 101.28], "Eastern Economic Corridor"),
            ([13.75, 14.98, 16.43], [100.50, 102.10, 102.82], "Bangkok–Northeast Corridor"),
            ([13.75, 11.81, 7.19], [100.50, 99.80, 100.59], "Southern Logistics Corridor"),
        ]
        for lats, lons, name in routes:
            fig.add_trace(go.Scattermapbox(
                lat=lats,
                lon=lons,
                mode="lines",
                line=dict(width=3, color="#f97316"),
                hoverinfo="text",
                text=name,
                name=name
            ))

    fig.update_layout(
        mapbox=dict(
            style="carto-positron",
            center=dict(lat=14.5, lon=101.0),
            zoom=4.7
        ),
        height=690,
        margin=dict(l=0, r=0, t=0, b=0),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=0.01,
            xanchor="left",
            x=0.01,
            bgcolor="rgba(255,255,255,0.85)"
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="note">
        <b>Prototype note:</b> This map uses mock province centroid data and bubble visualization for easy Streamlit deployment.
        For production, replace this with official province polygons, OGC services, or GeoJSON layers to create a true choropleth map.
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    st.markdown('<div class="section-card"><div class="mini-title">Province Popup / Detail Panel</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="popup-card">
        <div class="popup-title">{selected_row['province']}</div>
        <div class="small-muted">Total GHG Emissions</div>
        <div class="metric-value">{selected_row['emissions_mtco2e']:.1f} <span style="font-size:16px;">MtCO₂e</span></div>
        <hr>
        <div class="small-muted">Dominant Sector</div>
        <div style="font-size:20px;font-weight:800;color:#dc2626;">{selected_row['dominant_sector']}</div>
        <br>
        <div class="small-muted">YoY Change</div>
        <div style="font-size:20px;font-weight:800;color:{'#dc2626' if selected_row['yoy_change'] >= 0 else '#047857'};">
            {selected_row['yoy_change']:+.1f}%
        </div>
        <br>
        <div class="small-muted">Emission Level</div>
        <div style="font-size:18px;font-weight:800;">{selected_row['emission_level']}</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-card"><div class="mini-title">Emissions by Sector</div>', unsafe_allow_html=True)
    donut = px.pie(
        sector_df,
        values="emissions_mtco2e",
        names="sector",
        hole=0.55,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    donut.update_traces(textposition="inside", textinfo="percent+label")
    donut.update_layout(height=310, margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
    st.plotly_chart(donut, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Lower charts and table
# -----------------------------
chart1, chart2 = st.columns([1, 1], gap="large")

with chart1:
    st.markdown('<div class="section-card"><div class="mini-title">Top 5 Emitting Provinces</div>', unsafe_allow_html=True)
    top5 = province_df.sort_values("emissions_mtco2e", ascending=False).head(5)
    bar = px.bar(
        top5,
        x="province",
        y="emissions_mtco2e",
        text="emissions_mtco2e",
        labels={"province": "Province", "emissions_mtco2e": "MtCO₂e"},
    )
    bar.update_traces(texttemplate="%{text:.1f}", textposition="outside")
    bar.update_layout(height=350, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(bar, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with chart2:
    st.markdown('<div class="section-card"><div class="mini-title">Thailand GHG Emissions Trend</div>', unsafe_allow_html=True)
    line = px.line(
        trend_view,
        x="year",
        y="emissions_mtco2e",
        markers=True,
        text="emissions_mtco2e",
        labels={"year": "Year", "emissions_mtco2e": "MtCO₂e"},
    )
    line.update_traces(textposition="top center")
    line.update_layout(height=350, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(line, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="section-card"><div class="mini-title">Top Provinces by Total GHG Emissions</div>', unsafe_allow_html=True)
table_df = province_df.sort_values("emissions_mtco2e", ascending=False).copy()
table_df["rank"] = range(1, len(table_df) + 1)
table_df = table_df[[
    "rank", "province", "region", "dominant_sector", "emissions_mtco2e", "yoy_change", "share_pct", "emission_level"
]]
table_df.columns = [
    "Rank", "Province", "Region", "Dominant Sector", "Total GHG Emissions (MtCO₂e)",
    "YoY Change (%)", "Share (%)", "Emission Level"
]
st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "YoY Change (%)": st.column_config.NumberColumn(format="%.1f%%"),
        "Share (%)": st.column_config.NumberColumn(format="%.1f%%"),
        "Total GHG Emissions (MtCO₂e)": st.column_config.NumberColumn(format="%.1f"),
    }
)
st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Data management / platform features
# -----------------------------
tab1, tab2, tab3 = st.tabs(["📚 Metadata", "✅ Data Quality", "🔐 Access Control"])

with tab1:
    st.markdown("""
    **Layer metadata fields for production CCE Center**
    - Dataset name, description, owner, source system
    - Spatial coverage, temporal coverage, coordinate reference system
    - Update frequency, latest update time, data lineage
    - Data format: API, GeoJSON, GeoPackage, Raster, OGC WMS/WFS/OGC API
    - License, access condition, contact point
    """)

with tab2:
    dq = pd.DataFrame({
        "Dataset": ["Provincial Emissions", "Industrial Facilities", "Renewable Projects", "Forest Carbon Sink", "Air Quality Overlay"],
        "Latest Update": ["2025-04-30", "2025-04-28", "2025-04-25", "2025-04-20", "2025-04-30"],
        "Completeness": ["98%", "94%", "90%", "87%", "95%"],
        "Status": ["Updated", "Updated", "Review needed", "Delayed", "Updated"]
    })
    st.dataframe(dq, use_container_width=True, hide_index=True)

with tab3:
    acl = pd.DataFrame({
        "User Role": ["Public", "Internal Officer", "Analyst", "Administrator", "Executive"],
        "View Layers": ["Public only", "Internal + public", "All analytical layers", "All layers", "Summary + alerts"],
        "Export Data": ["No", "Limited", "Yes", "Yes", "Report only"],
        "Manage Layers": ["No", "No", "No", "Yes", "No"]
    })
    st.dataframe(acl, use_container_width=True, hide_index=True)

st.markdown("""
<div class="note">
    <b>Important:</b> All figures and locations in this prototype are illustrative mock data for pitch deck purposes only.
    They do not represent official Thailand GHG measurements.
</div>
""", unsafe_allow_html=True)
