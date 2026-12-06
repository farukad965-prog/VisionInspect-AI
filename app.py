
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="VisionInspect AI",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS DESIGN
# ==========================================

st.markdown(
    """
    <style>

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {
        color: #f8fafc;
    }

    .dashboard-title {
        font-size: 42px;
        font-weight: 800;
        color: #38bdf8;
        margin-bottom: 5px;
    }

    .dashboard-subtitle {
        font-size: 18px;
        color: #94a3b8;
        margin-bottom: 25px;
    }

    .metric-card {
        background-color: #172033;
        padding: 22px;
        border-radius: 12px;
        border: 1px solid #334155;
        text-align: center;
        margin-bottom: 15px;
    }

    .metric-label {
        font-size: 16px;
        color: #cbd5e1;
    }

    .metric-value {
        font-size: 38px;
        font-weight: bold;
        margin-top: 8px;
    }

    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 13px;
        padding: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# METRIC CARD FUNCTION
# ==========================================


def metric_card(label, value, color):

    st.markdown(
        f'<div class="metric-card">'
        f'<div class="metric-label">{label}</div>'
        f'<div class="metric-value" style="color: {color};">'
        f'{value}</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# ==========================================
# SIDEBAR CONTROL PANEL
# ==========================================

with st.sidebar:

    st.title("⚙️ Control Panel")

    st.markdown("CAD-Based Visual Inspection")

    st.success("System Online")

    st.divider()

    st.subheader("Inspection Configuration")

    
    available_datasets = sorted([
        folder.name
        for folder in DATASET_DIR.iterdir()
        if folder.is_dir()
        and (OUTPUT_DIR / folder.name).is_dir()
    ])

    if not available_datasets:
        st.error("No datasets found.")
        st.stop()

    selected_dataset = st.selectbox(
        "Select Dataset",
        available_datasets
    )

    sample_dir = DATASET_DIR / selected_dataset
    output_dir = OUTPUT_DIR / selected_dataset

    available_images = sorted([
        image.name
        for image in sample_dir.glob("*.png")
        if (output_dir / f"{image.stem}_inspection.csv").exists()
    ])

    if not available_images:
        st.warning("No inspection images found.")
        st.stop()

    selected_image = st.selectbox(
        "Select Inspection Image",
        available_images
    )

    filename = Path(selected_image).stem

    original_image_path = sample_dir / selected_image

    annotated_image_path = (
        output_dir / f"{filename}_annotated.png"
    )

    report_path = (
        output_dir / f"{filename}_inspection.csv"
    )

    st.success("Inspection data selected successfully!")


    report = pd.read_csv(report_path)

    total_components = len(report)

    present_count = int(
        (report["Status"] == "PRESENT").sum()
    )

    missing_count = int(
        (report["Status"] == "MISSING").sum()
    )

    unverifiable_count = int(
        (report["Status"] == "UNVERIFIABLE").sum()
    )



    st.divider()

    st.subheader("Technology Stack")

    st.markdown(
        """
        - Python
        - OpenCV
        - NumPy
        - Pandas
        - Streamlit
        - Plotly
        """
    )

    st.divider()

    st.caption("VisionInspect AI | Version 1.0")


# ==========================================
# MAIN DASHBOARD HEADER
# ==========================================

st.markdown(
    """
    <div class="dashboard-title">
        🔍 VisionInspect AI
    </div>

    <div class="dashboard-subtitle">
        Intelligent Industrial Component
        Inspection System
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# INSPECTION OVERVIEW
# ==========================================

st.header("📊 Inspection Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    metric_card(
        "Total Components",
        total_components,
        "#38bdf8"
    )

with col2:
    metric_card(
        "Present",
        present_count,
        "#22c55e"
    )

with col3:
    metric_card(
        "Missing",
        missing_count,
        "#ef4444"
    )

with col4:
    metric_card(
        "Unverifiable",
        unverifiable_count,
        "#eab308"
    )

st.divider()

# ==========================================
# VISUAL INSPECTION SECTION
# ==========================================

st.header("🖼️ Visual Inspection")

left, right = st.columns(2)

with left:

    st.subheader("Original Image")

    if original_image_path.exists():

        original_image = Image.open(
            original_image_path
        )

        st.image(
            original_image,
            caption="Original Assembly Image",
            width="stretch"
        )

    else:

        st.error("Original image not found.")

with right:

    st.subheader("Inspection Result")

    if annotated_image_path.exists():

        annotated_image = Image.open(
            annotated_image_path
        )

        st.image(
            annotated_image,
            caption="Annotated Inspection Result",
            width="stretch"
        )

    else:

        st.warning("Annotated image not found.")

st.markdown("#### Component Status Legend")

legend1, legend2, legend3 = st.columns(3)

with legend1:
    st.markdown("🟢 **PRESENT**")

with legend2:
    st.markdown("🔴 **MISSING**")

with legend3:
    st.markdown("🟡 **UNVERIFIABLE**")

st.divider()


# ==========================================
# INSPECTION ANALYTICS
# ==========================================

st.header("📈 Inspection Analytics")

status_data = pd.DataFrame({
    "Status": [
        "PRESENT",
        "MISSING",
        "UNVERIFIABLE"
    ],
    "Count": [
        present_count,
        missing_count,
        unverifiable_count
    ]
})

status_colors = {
    "PRESENT": "#22c55e",
    "MISSING": "#ef4444",
    "UNVERIFIABLE": "#eab308"
}

chart1, chart2 = st.columns(2)

# Donut Chart
with chart1:

    st.subheader("Component Status Distribution")

    pie_fig = px.pie(
        status_data,
        names="Status",
        values="Count",
        color="Status",
        color_discrete_map=status_colors,
        hole=0.55
    )

    pie_fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    pie_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=400,
        margin=dict(l=10, r=10, t=20, b=20),
        legend=dict(
            orientation="h",
            y=-0.1
        )
    )

    st.plotly_chart(
        pie_fig,
        width="stretch"
    )

# Bar Chart
with chart2:

    st.subheader("Component Status Comparison")

    bar_fig = px.bar(
        status_data,
        x="Status",
        y="Count",
        color="Status",
        color_discrete_map=status_colors,
        text="Count"
    )

    bar_fig.update_traces(
        textposition="outside"
    )

    bar_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=400,
        showlegend=False,
        xaxis_title="Component Status",
        yaxis_title="Number of Components",
        margin=dict(l=10, r=10, t=20, b=20)
    )

    bar_fig.update_yaxes(
        range=[0, max(total_components, 1) * 1.15]
    )

    st.plotly_chart(
        bar_fig,
        width="stretch"
    )

st.divider()

# ==========================================
# COMPONENT REPORT
# ==========================================

st.header("📋 Component Inspection Report")

st.markdown(
    "Detailed component-wise inspection "
    "results for the selected assembly image."
)

# Report Information
st.caption(
    f"Dataset: {selected_dataset} | "
    f"Image: {selected_image} | "
    f"Total Components: {total_components}"
)


# Status Color Function
def highlight_status(value):

    if value == "PRESENT":
        return (
            "background-color: #14532d; "
            "color: #86efac; "
            "font-weight: bold;"
        )

    elif value == "MISSING":
        return (
            "background-color: #7f1d1d; "
            "color: #fca5a5; "
            "font-weight: bold;"
        )

    elif value == "UNVERIFIABLE":
        return (
            "background-color: #713f12; "
            "color: #fde047; "
            "font-weight: bold;"
        )

    return ""


# ==========================================
# REPORT FILTERING AND SEARCH
# ==========================================

filter_col1, filter_col2 = st.columns(2)

with filter_col1:

    search_query = st.text_input(
        "Search Component",
        placeholder="Enter component name or ID..."
    )

with filter_col2:

    selected_status = st.selectbox(
        "Filter by Status",
        [
            "ALL",
            "PRESENT",
            "MISSING",
            "UNVERIFIABLE"
        ]
    )


# Create a copy of the original report
filtered_report = report.copy()


# Apply Status Filter
if selected_status != "ALL":

    filtered_report = filtered_report[
        filtered_report["Status"] == selected_status
    ]


# Apply Search Filter
if search_query.strip():

    query = search_query.strip()

    name_match = (
        filtered_report["Component Name"]
        .astype(str)
        .str.contains(
            query,
            case=False,
            regex=False,
            na=False
        )
    )

    id_match = (
        filtered_report["Component ID"]
        .astype(str)
        .eq(query)
    )

    filtered_report = filtered_report[
        name_match | id_match
    ]


# Display Filtered Report
if filtered_report.empty:

    st.warning(
        "No matching components found."
    )

else:

    styled_report = filtered_report.style.map(
        highlight_status,
        subset=["Status"]
    )

    st.dataframe(
        styled_report,
        width="stretch",
        height=450,
        hide_index=True
    )


# Display Record Count
st.caption(
    f"Showing {len(filtered_report)} "
    f"of {len(report)} component records."
)

st.divider()

# ==========================================
# DOWNLOADABLE INSPECTION REPORTS
# ==========================================

st.header("📥 Download Inspection Results")

st.markdown(
    "Download inspection reports and "
    "annotated images for documentation "
    "and further analysis."
)

download_col1, download_col2, download_col3 = st.columns(3)


# Download Full Inspection Report
with download_col1:

    full_csv = report.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📄 Download Full Report",
        data=full_csv,
        file_name=(
            f"{selected_dataset}_"
            f"{filename}_inspection.csv"
        ),
        mime="text/csv",
        width="stretch"
    )

    st.caption(
        f"All {len(report)} component records"
    )


# Download Filtered Inspection Report
with download_col2:

    filtered_csv = filtered_report.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📋 Download Filtered Report",
        data=filtered_csv,
        file_name=(
            f"{selected_dataset}_"
            f"{filename}_filtered.csv"
        ),
        mime="text/csv",
        width="stretch",
        disabled=filtered_report.empty
    )

    st.caption(
        f"{len(filtered_report)} selected records"
    )


# Download Annotated Inspection Image
with download_col3:

    if annotated_image_path.exists():

        image_bytes = annotated_image_path.read_bytes()

        st.download_button(
            label="🖼️ Download Annotated Image",
            data=image_bytes,
            file_name=(
                f"{selected_dataset}_"
                f"{filename}_annotated.png"
            ),
            mime="image/png",
            width="stretch"
        )

        st.caption(
            "Color-coded visual inspection result"
        )

    else:

        st.warning(
            "Annotated image not available."
        )


st.divider()

# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        VisionInspect AI |
        CAD-Based Visual Quality Inspection |
        Version 1.0
    </div>
    """,
    unsafe_allow_html=True
)
