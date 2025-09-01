# AI4 India - Project & Team Gallery

A **Streamlit-based Project Gallery** to showcase projects and teams of the AI4 India initiative. This app allows users to explore projects, view project details, and check team information including members and their GitLab usernames.  

---

## Features

- **Project Gallery**
  - Displays all projects in a modern card layout.
  - Each card shows:
    - Project Name
    - Team Name
    - Project Description
    - Buttons for:
      - 🌐 Live Demo (Production URL)
      - 📂 GitLab Repo
    - ℹ️ Info button to view team details.

- **Team Information**
  - Clicking the ℹ️ button on a project card navigates to a team details page.
  - Team details table includes:
    - Serial Number (starting from 1)
    - Member Name
    - GitLab Username
  - Displays additional team info or description.
  - Shows all projects associated with the team.

- **Modern & Responsive UI**
  - Cards styled with border-radius, shadows, and hover effects.
  - Three cards per row layout for desktop, automatically adjusts on smaller screens.

---

## CSV File Requirements

The app uses **two CSV files**:

### 1. `projects.csv`

| Column Name     | Description                                      |
|-----------------|--------------------------------------------------|
| Project Name    | Name of the project                               |
| Team Name       | Team responsible for the project                  |
| Description     | Short description of the project                 |
| GitLab Repo     | URL to the GitLab repository                      |
| Production URL  | URL to the live demo or deployed project         |

**Sample:**

```csv
Project Name,Team Name,Description,GitLab Repo,Production URL
LifeStream,Blood Bank Team,Full-stack blood bank management system,https://gitlab.com/example/lifestream,https://lifestream-demo.com
Mana-Corpus,NLP Team,Corpus analysis and visualization dashboard,https://gitlab.com/example/manacorpus,https://manacorpus-demo.com
ICFAI Dashboard,Student Team,Streamlit app for student activity tracking,https://gitlab.com/example/icfaidashboard,https://icfaidashboard-demo.com
