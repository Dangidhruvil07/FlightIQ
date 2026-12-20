import streamlit as st
import plotly.express as px
import pandas as pd

from dbhelper import DB

st.set_page_config(
    page_title="FlightIQ | Flight Analytics",
    page_icon="✈️",
    layout="wide"
)

# ------------------------------------------------------------------
# Design tokens
#   ink     #0B1F3A  deep night-sky navy (sidebar, headings)
#   sky     #EAF1FB  page background
#   cobalt  #0B5FFF  primary accent
#   cyan    #38BDF8  secondary accent
#   amber   #F59E0B  runway-light highlight
#   mist    #DCE6F5  borders / gridlines
# ------------------------------------------------------------------
PALETTE = ["#0B5FFF", "#38BDF8", "#F59E0B", "#14B8A6", "#6366F1", "#F472B6", "#64748B"]
BLUE_SCALE = ["#CFE3FF", "#7FB0FF", "#0B5FFF", "#0A2E7A"]
FONT = "DM Sans, sans-serif"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=DM+Sans:wght@400;500;600&display=swap');

html, body, [class*="css"], .stApp, .stMarkdown, p, label, span {
    font-family: 'DM Sans', sans-serif;
}

/* ---------- page ---------- */
.stApp {
    background:
        radial-gradient(1200px 500px at 85% -10%, rgba(56,189,248,0.18), transparent 60%),
        linear-gradient(180deg, #EAF1FB 0%, #F6F9FE 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1280px;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

h1, h2, h3 {
    font-family: 'Bricolage Grotesque', sans-serif;
    color: #0B1F3A;
    letter-spacing: -0.02em;
}

h3, [data-testid="stHeading"] h3 {
    font-weight: 700;
    font-size: 1.35rem;
    margin-top: 0.6rem;
}

hr {
    border-color: #DCE6F5;
}

/* ---------- main-area text: always black ---------- */
[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] [data-testid="stWidgetLabel"] p,
[data-testid="stMain"] [data-testid="stCaptionContainer"],
[data-testid="stMain"] [data-testid="stMarkdownContainer"],
[data-testid="stMain"] [data-testid="stAlert"] *,
[data-testid="stMain"] div[data-baseweb="select"] div,
[data-testid="stMain"] div[data-baseweb="select"] span,
[data-testid="stMain"] [data-testid="stMetricLabel"] p,
[data-testid="stMain"] [data-testid="stMetricValue"],
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] strong,
[data-testid="stMain"] em,
[data-testid="stMain"] ul,
[data-testid="stMain"] ol,
[data-testid="stMain"] li *,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] *,
.about-card,
.about-card * {
    color: #000000 !important;
}

/* keep white text where the background is dark */
.stApp .hero,
.stApp .hero * {
    color: #ffffff !important;
}

.stApp .hero p {
    color: #DCEBFF !important;
}

.stApp .stButton button,
.stApp .stButton button p {
    color: #ffffff !important;
}

/* ---------- hero ---------- */
.hero {
    position: relative;
    overflow: hidden;
    padding: 34px 40px;
    border-radius: 20px;
    margin-bottom: 26px;
    color: #ffffff;
    background:
        url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='900' height='260' viewBox='0 0 900 260' fill='none'><path d='M20 230 C 260 20, 600 20, 880 200' stroke='rgba(255,255,255,0.35)' stroke-width='2' stroke-dasharray='3 9' stroke-linecap='round'/><circle cx='20' cy='230' r='6' fill='rgba(255,255,255,0.8)'/><circle cx='880' cy='200' r='6' fill='rgb(245,158,11)'/></svg>") right center / cover no-repeat,
        linear-gradient(115deg, #0B1F3A 0%, #0A3A8F 55%, #0B5FFF 100%);
    box-shadow: 0 14px 34px rgba(11, 31, 58, 0.22);
}

.hero h1 {
    margin: 0;
    padding: 0;
    color: #ffffff;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800;
    font-size: 2.3rem;
    line-height: 1.1;
}

.hero p {
    margin: 10px 0 0 0;
    color: #BFD6F6;
    font-size: 1.02rem;
    max-width: 560px;
}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B1F3A 0%, #0A2A5C 100%);
    border-right: 1px solid rgba(255,255,255,0.06);
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

[data-testid="stSidebar"] h1 {
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800;
    font-size: 1.7rem;
    color: #ffffff;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #8FB0E3;
}

[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 10px;
}

[data-testid="stSidebar"] div[data-baseweb="select"] > div:hover {
    border-color: #F59E0B;
}

/* ---------- metric cards ---------- */
[data-testid="stMetric"] {
    background-color: #ffffff;
    padding: 20px 22px;
    border-radius: 16px;
    border: 1px solid #DCE6F5;
    border-top: 4px solid #0B5FFF;
    box-shadow: 0 6px 18px rgba(11, 31, 58, 0.06);
}

[data-testid="stMetricLabel"] p {
    color: #5B6B85;
    font-weight: 500;
    font-size: 0.92rem;
}

[data-testid="stMetricValue"] {
    color: #0B1F3A;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800;
    letter-spacing: -0.02em;
}

/* the last metric (fare) gets the amber accent */
[data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {
    border-top-color: #F59E0B;
}

/* ---------- charts + tables as panels ---------- */
[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #DCE6F5;
    border-radius: 16px;
    padding: 12px 12px 4px 12px;
    box-shadow: 0 6px 18px rgba(11, 31, 58, 0.05);
}

[data-testid="stDataFrame"] {
    background: #ffffff;
    border: 1px solid #DCE6F5;
    border-radius: 14px;
    padding: 6px;
    box-shadow: 0 6px 18px rgba(11, 31, 58, 0.05);
}

/* ---------- inputs ---------- */
.stApp div[data-baseweb="select"] > div {
    border-radius: 10px;
}

.stButton button {
    background: linear-gradient(135deg, #0B5FFF 0%, #0A46C9 100%);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 26px;
    font-weight: 600;
    box-shadow: 0 6px 16px rgba(11, 95, 255, 0.28);
    transition: transform 0.12s ease, box-shadow 0.12s ease;
}

.stButton button:hover {
    background: linear-gradient(135deg, #0A52E0 0%, #083AA8 100%);
    color: white;
    transform: translateY(-1px);
    box-shadow: 0 9px 20px rgba(11, 95, 255, 0.34);
}

.stButton button:focus-visible {
    outline: 3px solid #F59E0B;
    outline-offset: 2px;
}

/* ---------- alerts ---------- */
[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid #DCE6F5;
}

/* ---------- about ---------- */
.about-card {
    background: #ffffff;
    border: 1px solid #DCE6F5;
    border-radius: 16px;
    padding: 24px 28px;
    box-shadow: 0 6px 18px rgba(11, 31, 58, 0.05);
}

@media (prefers-reduced-motion: reduce) {
    .stButton button { transition: none; }
}
</style>
""", unsafe_allow_html=True)


def page_header(title, caption):
    st.markdown(
        f"""
        <div class="hero">
            <h1>{title}</h1>
            <p>{caption}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_fig(fig, **layout):
    fig.update_layout(
        font=dict(family=FONT, color="#000000", size=13),
        legend=dict(font=dict(color="#000000")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=20, b=20, l=20, r=20),
        hoverlabel=dict(
            bgcolor="#0B1F3A",
            font=dict(family=FONT, color="#ffffff")
        ),
        **layout
    )
    fig.update_xaxes(
        showgrid=False,
        linecolor="#DCE6F5",
        tickfont=dict(color="#000000"),
        title_font=dict(color="#000000")
    )
    fig.update_yaxes(
        gridcolor="#E8EEF8",
        zeroline=False,
        tickfont=dict(color="#000000"),
        title_font=dict(color="#000000")
    )
    return fig


@st.cache_resource
def get_db():
    return DB()


try:
    db = get_db()
except Exception as e:
    st.error(str(e))
    st.stop()


st.sidebar.title("✈ FlightIQ")
st.sidebar.caption("FLIGHT DATA ANALYSIS")

user_option = st.sidebar.selectbox(
    "Navigation",
    ["Overview", "Check Flights", "Analytics", "About"]
)


if user_option == "Overview":

    page_header(
        "Flight Analytics Dashboard",
        "Explore flight records, airlines and routes."
    )

    total, airlines, routes, avg_price = db.fetch_summary()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Flight Records", f"{total:,}")
    col2.metric("Airlines", airlines)
    col3.metric("Unique Routes", routes)
    col4.metric(
        "Average Fare",
        f"₹{avg_price:,.0f}" if avg_price else "N/A"
    )

    st.write("")

    st.subheader("Airline Distribution")

    airline, frequency = db.fetch_airline_frequency()

    fig = px.pie(
        names=airline,
        values=frequency,
        hole=0.6,
        color_discrete_sequence=PALETTE
    )

    fig.update_traces(
        textposition="outside",
        textinfo="percent",
        textfont=dict(color="#000000"),
        marker=dict(line=dict(color="#ffffff", width=3))
    )

    style_fig(fig, height=420)

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Average Fare by Airline")

    data = db.airline_average_price()

    fig = px.bar(
        x=[item[0] for item in data],
        y=[float(item[1]) for item in data],
        labels={
            "x": "Airline",
            "y": "Average Fare (₹)"
        },
        color=[item[0] for item in data],
        color_discrete_sequence=PALETTE
    )

    fig.update_traces(marker_line_width=0)
    fig.update_layout(bargap=0.35)

    style_fig(fig, height=420, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)


elif user_option == "Check Flights":

    page_header(
        "Find Flights",
        "Search flight records between two cities."
    )

    city = db.fetch_city_names()

    col1, col2 = st.columns(2)

    with col1:
        source = st.selectbox("Source City", city)

    with col2:
        destination = st.selectbox("Destination City", city)

    if st.button("Search Flights"):

        if source == destination:
            st.warning("Source and destination must be different.")

        else:
            results = db.fetch_all_flights(source, destination)

            if results:

                st.success(f"{len(results)} matching records found.")

                df = pd.DataFrame(
                    results,
                    columns=[
                        "Airline",
                        "Route",
                        "Departure",
                        "Duration",
                        "Stops",
                        "Price (₹)"
                    ]
                )

                st.dataframe(df, use_container_width=True)

            else:
                st.info("No matching flight records found.")


elif user_option == "Analytics":

    page_header(
        "Flight Analytics",
        "Explore flight patterns in the dataset."
    )

    airline, frequency = db.fetch_airline_frequency()

    st.subheader("Flights by Airline")

    fig = px.bar(
        x=airline,
        y=frequency,
        labels={
            "x": "Airline",
            "y": "Flight Records"
        },
        color=frequency,
        color_continuous_scale=BLUE_SCALE
    )

    fig.update_traces(marker_line_width=0)
    fig.update_layout(bargap=0.35)

    style_fig(fig, height=420, coloraxis_showscale=False)

    st.plotly_chart(fig, use_container_width=True)

    city, frequency = db.busy_airport()

    st.subheader("Busiest Airports")

    fig = px.bar(
        x=city,
        y=frequency,
        labels={
            "x": "City",
            "y": "Total Flight Records"
        },
        color=frequency,
        color_continuous_scale=BLUE_SCALE
    )

    fig.update_traces(marker_line_width=0)
    fig.update_layout(bargap=0.35)

    style_fig(fig, height=420, coloraxis_showscale=False)

    st.plotly_chart(fig, use_container_width=True)

    monthly_data = db.monthly_frequency()

    st.subheader("Monthly Flight Records")

    if monthly_data:

        monthly_df = pd.DataFrame(
            monthly_data,
            columns=["Month", "Flight Records"]
        )

        fig = px.line(
            monthly_df,
            x="Month",
            y="Flight Records",
            markers=True,
            labels={
                "Month": "Journey Month",
                "Flight Records": "Total Records"
            }
        )

        fig.update_traces(
            line=dict(color="#0B5FFF", width=3.5, shape="spline"),
            marker=dict(
                size=10,
                color="#ffffff",
                line=dict(color="#F59E0B", width=3)
            ),
            fill="tozeroy",
            fillcolor="rgba(11, 95, 255, 0.10)"
        )

        style_fig(fig, height=420, hovermode="x unified")

        fig.update_xaxes(
            tickformat="%b %Y",
            tickangle=-30
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No monthly records available.")


elif user_option == "About":

    page_header(
        "About FlightIQ",
        "A flight data analysis project built on Python, SQL and Streamlit."
    )

    st.markdown("""
<div class="about-card">
<p>FlightIQ is a flight data analysis project built using Python, SQL, MySQL and Streamlit.</p>
<p>The project explores:</p>
<ul>
<li>Airline distribution</li>
<li>Flight routes</li>
<li>Airport activity</li>
<li>Flight records by month</li>
<li>Average flight fares</li>
<li>Flight search by source and destination</li>
</ul>
<p><strong>Technologies Used</strong></p>
<ul>
<li>Python</li>
<li>Pandas</li>
<li>MySQL / MariaDB</li>
<li>Streamlit</li>
<li>Plotly</li>
</ul>
</div>
""", unsafe_allow_html=True)

    st.write("")

    st.info(
        "This dashboard describes the records in the supplied dataset. "
        "It does not provide live flight schedules or booking availability."
    )
