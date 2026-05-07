import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="EduAnalytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------

st.markdown("""
<style>
    .main {
        background: #0f172a;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #f8fafc;
    }

    .subtitle {
        color: #cbd5e1;
        font-size: 18px;
        margin-bottom: 25px;
    }

    .kpi-card {
        background: linear-gradient(135deg, rgba(30,41,59,0.95), rgba(15,23,42,0.95));
        border: 1px solid rgba(148,163,184,0.18);
        border-radius: 22px;
        padding: 24px;
        box-shadow: 0 18px 45px rgba(0,0,0,0.25);
    }

    .kpi-label {
        color: #94a3b8;
        font-size: 15px;
        font-weight: 600;
        margin-bottom: 8px;
    }

    .kpi-value {
        color: #86efac;
        font-size: 38px;
        font-weight: 800;
    }

    .insight-box {
        background: rgba(15,23,42,0.85);
        border: 1px solid rgba(56,189,248,0.25);
        border-radius: 22px;
        padding: 22px;
        margin-top: 10px;
        box-shadow: 0 18px 45px rgba(0,0,0,0.25);
    }

    .insight-box p {
        color: #cbd5e1;
        font-size: 16px;
        line-height: 1.6;
    }

    .section-title {
        margin-top: 20px;
        margin-bottom: 10px;
        font-size: 26px;
        font-weight: 800;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("students_data.csv")

df["Final_Average"] = (
    df["Monthly_Test"] +
    df["Bimonthly_Test"] +
    df["Tasks"]
) / 3

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("📚 Filters")

selected_class = st.sidebar.selectbox(
    "Select Class",
    ["All"] + sorted(df["Class"].unique())
)

if selected_class == "All":
    available_subjects = sorted(df["Subject"].unique())
else:
    available_subjects = sorted(
        df[df["Class"] == selected_class]["Subject"].unique()
    )

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    ["All"] + available_subjects
)

filtered_df = df.copy()

if selected_class != "All":
    filtered_df = filtered_df[filtered_df["Class"] == selected_class]

if selected_subject != "All":
    filtered_df = filtered_df[filtered_df["Subject"] == selected_subject]

# -----------------------------
# HEADER
# -----------------------------

st.title("📊 EduAnalytics")
st.markdown(
    "<p class='subtitle'>A premium student performance dashboard for academic insights, attendance analysis and data-driven education.</p>",
    unsafe_allow_html=True
)

# -----------------------------
# METRICS
# -----------------------------

average_monthly = filtered_df["Monthly_Test"].mean()
average_bimonthly = filtered_df["Bimonthly_Test"].mean()
average_attendance = filtered_df["Attendance"].mean()
average_final = filtered_df["Final_Average"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📘 Monthly Avg</div>
        <div class="kpi-value">{average_monthly:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📝 Bimonthly Avg</div>
        <div class="kpi-value">{average_bimonthly:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">✅ Attendance Avg</div>
        <div class="kpi-value">{average_attendance:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🎯 Final Avg</div>
        <div class="kpi-value">{average_final:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -----------------------------
# AUTOMATIC INSIGHTS
# -----------------------------

best_student = filtered_df.loc[filtered_df["Final_Average"].idxmax()]
lowest_attendance = filtered_df.loc[filtered_df["Attendance"].idxmin()]

correlation = filtered_df["Attendance"].corr(filtered_df["Final_Average"])

st.markdown("<div class='section-title'>🧠 Automatic Insights</div>", unsafe_allow_html=True)

st.markdown(f"""
<div class="insight-box">
    <p>🏆 <strong>Top performer:</strong> {best_student["Student"]} has the highest final average, with {best_student["Final_Average"]:.1f}.</p>
    <p>⚠️ <strong>Attendance alert:</strong> {lowest_attendance["Student"]} has the lowest attendance rate, with {lowest_attendance["Attendance"]}%.</p>
    <p>📈 <strong>Attendance-performance correlation:</strong> {correlation:.2f}. A positive value suggests that higher attendance may be associated with better performance.</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# CHARTS
# -----------------------------

st.markdown("<div class='section-title'>📈 Performance Overview</div>", unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    fig_bar = px.bar(
        filtered_df,
        x="Student",
        y="Final_Average",
        color="Class",
        title="Final Average by Student",
        text_auto=True
    )

    fig_bar.update_layout(
        template="plotly_dark",
        height=460,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.75)",
        title_font_size=20
    )

    st.plotly_chart(fig_bar, use_container_width=True)

with chart_col2:
    fig_scatter = px.scatter(
        filtered_df,
        x="Attendance",
        y="Final_Average",
        color="Subject",
        size="Tasks",
        hover_name="Student",
        title="Attendance vs Final Average"
    )

    fig_scatter.update_layout(
        template="plotly_dark",
        height=460,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.75)",
        title_font_size=20
    )

    st.plotly_chart(fig_scatter, use_container_width=True)

# -----------------------------
# DISTRIBUTION CHART
# -----------------------------

fig_hist = px.histogram(
    filtered_df,
    x="Final_Average",
    nbins=8,
    color="Class",
    title="Grade Distribution"
)

fig_hist.update_layout(
    template="plotly_dark",
    height=430,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,23,42,0.75)",
    title_font_size=20
)

st.plotly_chart(fig_hist, use_container_width=True)

# -----------------------------
# EVOLUTION CHART
# -----------------------------

fig_line = px.line(
    filtered_df,
    x="Student",
    y=["Monthly_Test", "Bimonthly_Test", "Final_Average"],
    markers=True,
    title="Academic Performance Evolution"
)

fig_line.update_layout(
    template="plotly_dark",
    height=500,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,23,42,0.75)",
    title_font_size=20
)

st.plotly_chart(fig_line, use_container_width=True)

# -----------------------------
# TABLE
# -----------------------------

st.markdown("<div class='section-title'>📋 Student Data</div>", unsafe_allow_html=True)

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -----------------------------
# DATA TABLE
# -----------------------------

st.subheader("📋 Student Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)