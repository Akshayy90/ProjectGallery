import streamlit as st
import pandas as pd
from pathlib import Path

# Set page config
st.set_page_config(page_title="AI4 India Project Gallery", layout="wide")

# Load CSV helper
@st.cache_data
def load_csv(path: str):
    if not Path(path).exists():
        st.error(f"CSV file not found: {path}")
        st.stop()
    return pd.read_csv(path)

# Load dataset
projects = load_csv("projects.csv")

# Normalize column names
projects.columns = projects.columns.str.strip()

# Validate required columns
proj_required = {"Project Name", "Institute Name", "GitLab Repo", "Production URL"}
if not proj_required.issubset(projects.columns):
    st.error(f"projects.csv is missing required columns: {', '.join(proj_required - set(projects.columns))}")
    st.stop()

# -------------------------------
# Sidebar Filter for Institutes
# -------------------------------
st.sidebar.header("🔎 Filter Projects")
institutes = sorted(projects["Institute Name"].dropna().unique())
selected_institute = st.sidebar.selectbox("Select Institute", ["All"] + institutes)

if selected_institute != "All":
    filtered_projects = projects[projects["Institute Name"] == selected_institute]
else:
    filtered_projects = projects

# Always show project count
st.sidebar.success(f"📊 Total Projects: {len(filtered_projects)}")

# -------------------------------
# Main gallery UI
# -------------------------------
st.markdown("""
    <div style='text-align: center; margin: -30px 0 20px 0;'>
        <h1 style='display: inline-block; 
                   padding: 15px 30px; 
                   border: 2px solid var(--primary-color, #4a86e8); 
                   border-radius: 8px; 
                   box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            🚀 Build AI4 India - Project Gallery
        </h1>
    </div>
""", unsafe_allow_html=True)

# -------------------------------
# CSS for gradient cards (with white text)
# -------------------------------
st.markdown("""
<style>
.project-card {
    border-radius: 14px;
    padding: 20px;
    border: 1px solid rgba(200,200,200,0.3);
    box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    position: relative;
    height: 100%;
    display: flex;
    flex-direction: column;
    margin-bottom: 20px;
    transition: transform 0.25s, box-shadow 0.25s;
    background: linear-gradient(135deg, rgba(74,134,232,0.4), rgba(40,167,69,0.4));
    color: white;
}

[data-theme="dark"] .project-card {
    background: linear-gradient(135deg, rgba(74,134,232,0.6), rgba(40,167,69,0.6));
    color: white;
}

.project-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(0,0,0,0.2);
}

.project-card h3 {
    margin: 0 0 12px 0;
    font-size: 1.15rem;
    min-height: 2.5em;
    font-weight: 700;
    padding-right: 20px;
    color: white;
}

.project-card p {
    margin: 0 0 16px 0;
    flex-grow: 1;
    font-size: 0.95rem;
    line-height: 1.5;
    color: white;
}

.project-buttons {
    display: flex;
    gap: 10px;
    margin-top: auto;
}

.project-buttons a {
    text-decoration: none;
    padding: 8px 12px;
    border-radius: 6px;
    text-align: center;
    flex: 1;
    font-size: 0.9rem;
    transition: all 0.2s;
    background: rgba(255,255,255,0.1);
    color: white;
}

.project-buttons a:hover {
    transform: translateY(-2px);
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# Display project cards in grid
# -------------------------------
if filtered_projects.empty:
    st.info("No projects available for the selected institute.")
else:
    cols_per_row = 3
    for i in range(0, len(filtered_projects), cols_per_row):
        cols = st.columns(cols_per_row, gap="large")
        for col_idx in range(cols_per_row):
            if i + col_idx < len(filtered_projects):
                row = filtered_projects.iloc[i + col_idx]
                with cols[col_idx]:
                    st.markdown(f"""
                        <div class='project-card'>
                            <h3>{row['Project Name']}</h3>
                            <p><strong>Institute:</strong> {row['Institute Name']}</p>
                            <div class='project-buttons'>
                                <a href="{row['Production URL']}" target="_blank">🌐 Live Demo</a>
                                <a href="{row['GitLab Repo']}" target="_blank">📂 GitLab Repo</a>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
