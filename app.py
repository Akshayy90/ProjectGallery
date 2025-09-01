import streamlit as st
import pandas as pd
from pathlib import Path
import urllib.parse

# Set page config
st.set_page_config(page_title="AI4 India Project Gallery", layout="wide")

# Helper function to get URL parameters
def get_url_param(param):
    return st.query_params.get(param, None)

# Load CSV helper
@st.cache_data
def load_csv(path: str):
    if not Path(path).exists():
        st.error(f"CSV file not found: {path}")
        st.stop()
    return pd.read_csv(path)

# Load datasets
projects = load_csv("projects.csv")
teaminfo = load_csv("teaminfo.csv")

# Normalize column names by stripping whitespace
teaminfo.columns = teaminfo.columns.str.strip()
projects.columns = projects.columns.str.strip()

# Validate required columns
proj_required = {"Project Name", "Institute Name", "GitLab Repo", "Production URL"}
team_required = {"Team Name", "Members", "GitLab Username", "Extra Info"}

if not proj_required.issubset(projects.columns):
    st.error(f"projects.csv is missing required columns: {', '.join(proj_required - set(projects.columns))}")
    st.stop()

if not team_required.issubset(teaminfo.columns):
    st.error(f"teaminfo.csv is missing required columns: {', '.join(team_required - set(teaminfo.columns))}")
    st.stop()

# Convert teaminfo into dict for quick lookup
team_dict = {}
for _, row in teaminfo.iterrows():
    team_name = row["Team Name"]
    # Split members and usernames by semicolon
    members = [m.strip() for m in str(row["Members"]).split(";")]
    usernames = [u.strip() for u in str(row["GitLab Username"]).split(";")]
    team_dict[team_name] = {
        "Members": members,
        "Usernames": usernames,
        "Extra Info": row["Extra Info"]
    }

# Check if we should show team details
show_team = st.query_params.get("team")

# Initialize session state for team info
if 'current_team' not in st.session_state:
    st.session_state.current_team = None

# If team is selected from URL, update session state
if show_team and show_team in team_dict:
    st.session_state.current_team = show_team

# Show team details if a team is selected
if st.session_state.current_team and st.session_state.current_team in team_dict:
    team_name = st.session_state.current_team
    team_info = team_dict[team_name]

    # Back button
    if st.button("← Back to Gallery"):
        st.session_state.current_team = None
        st.query_params.clear()
        st.rerun()

    st.title(f"Team: {team_name}")

    # Display team members table with serial number and GitLab username
    st.subheader("Team Members")
    members_data = {
        "S.No": list(range(1, len(team_info["Members"]) + 1)),
        "Member Name": team_info["Members"],
        "GitLab Username": team_info["Usernames"]
    }
    members_df = pd.DataFrame(members_data)
    st.table(members_df)

    st.subheader("Team Extra Info")
    st.write(team_info["Extra Info"])

    # Show projects by this team
    team_projects = projects[projects["Institute Name"] == team_name]
    if not team_projects.empty:
        st.subheader("Projects by This Team")
        for _, project in team_projects.iterrows():
            with st.expander(project["Project Name"], expanded=False):
                st.markdown(f"""
                    <div style='display:flex;gap:8px;margin-top:10px'>
                        <a href="{project['Production URL']}" target="_blank" 
                           style='text-decoration:none;padding:8px 12px;border-radius:8px;
                                  border:1px solid #0366d6;'>🌐 Live Demo</a>
                        <a href="{project['GitLab Repo']}" target="_blank" 
                           style='text-decoration:none;padding:8px 12px;border-radius:8px;
                                  border:1px solid #28a745;'>📂 GitLab Repo</a>
                    </div>
                """, unsafe_allow_html=True)

else:
    # Show main gallery
    st.markdown("""
        <div style='text-align: center; margin: -30px 0 20px 0;'>
            <h1 style='display: inline-block; 
                       padding: 15px 30px; 
                       border: 2px solid #4a86e8; 
                       border-radius: 8px; 
                       box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                🚀 Build AI4 India - Project Gallery
            </h1>
        </div>
    """, unsafe_allow_html=True)

    # Add custom CSS for consistent card sizing and spacing
    st.markdown("""
    <style>
    .project-card {
        border-radius: 12px;
        padding: 20px;
        border: 1px solid #e6e6e6;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        position: relative;
        height: 100%;
        display: flex;
        flex-direction: column;
        margin-bottom: 20px;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .project-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .project-card h3 {
        margin: 0 0 12px 0;
        font-size: 1.1rem;
        min-height: 2.5em;
        color: white;
        font-weight: bold;
        padding-right: 20px;
    }
    .project-card p {
        margin: 0 0 16px 0;
        color: #555;
        flex-grow: 1;
        font-size: 0.95rem;
        line-height: 1.5;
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
    }
    .project-buttons a:hover {
        transform: translateY(-1px);
    }
    .info-button {
        position: absolute;
        top: 12px;
        right: 12px;
        text-decoration: none;
        font-size: 1.1em;
        width: 24px;
        height: 24px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;

    }
    .info-button:hover {

    }
    </style>
    """, unsafe_allow_html=True)

    # Display project cards in a responsive grid
    cols_per_row = 3
    for i in range(0, len(projects), cols_per_row):
        cols = st.columns(cols_per_row, gap="large")
        for col_idx in range(cols_per_row):
            if i + col_idx < len(projects):
                row = projects.iloc[i + col_idx]
                with cols[col_idx]:
                    st.markdown(f"""
                        <div class='project-card'>
                            <a href="?team={urllib.parse.quote(row['Institute Name'])}" class='info-button' title='View Team Info'>ℹ️</a>
                            <h3>{row['Project Name']}</h3>
                            <p><strong>Institute:</strong> {row['Institute Name']}</p>
                            <div class='project-buttons'>
                                <a href="{row['Production URL']}" target="_blank" 
                                   style='border:1px solid #0366d6; color: #0366d6;'>🌐 Live Demo</a>
                                <a href="{row['GitLab Repo']}" target="_blank" 
                                   style='border:1px solid #28a745; color: #28a745;'>📂 GitLab Repo</a>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
