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
proj_required = {"Project Name", "Team Name", "Description", "GitLab Repo", "Production URL"}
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
    team_projects = projects[projects["Team Name"] == team_name]
    if not team_projects.empty:
        st.subheader("Projects by This Team")
        for _, project in team_projects.iterrows():
            with st.expander(project["Project Name"], expanded=False):
                st.write(project["Description"])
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

    # Display project cards
    cols_per_row = 3
    for i, row in projects.iterrows():
        col_idx = i % cols_per_row
        if col_idx == 0:
            cols = st.columns(cols_per_row, gap="large")

        with cols[col_idx]:
            # Card with info button
            st.markdown(f"""
                <div style='border-radius:12px;padding:18px;border:1px solid #e6e6e6;
                            box-shadow: 0 2px 6px rgba(0,0,0,0.05); position:relative;'>
                    <div style='position:absolute; top:10px; right:10px;'>
                        <a href="?team={urllib.parse.quote(row['Team Name'])}" style='text-decoration:none;' onclick="return true;">ℹ️</a>
                    </div>
                    <h3 style='margin:0'>{row['Project Name']}</h3>
                    <p style='margin:6px 0 0; color:#555'><strong>Team:</strong> {row['Team Name']}</p>
                    <p style='margin:8px 0 10px; color:#333'>{row['Description']}</p>
                    <div style='display:flex;gap:8px'>
                        <a href="{row['Production URL']}" target="_blank" 
                           style='text-decoration:none;padding:8px 12px;border-radius:8px;
                                  border:1px solid #0366d6;'>🌐 Live Demo</a>
                        <a href="{row['GitLab Repo']}" target="_blank" 
                           style='text-decoration:none;padding:8px 12px;border-radius:8px;
                                  border:1px solid #28a745;'>📂 GitLab Repo</a>
                    </div>
                </div>
            """, unsafe_allow_html=True)
