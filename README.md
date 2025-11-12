# Agile with AI & Automation

Make your company more agile using **AI-assisted delivery** and **automation**.  
This repository is a practical, opinionated starter kit that you can fork and adapt.

## ⭐ What you get
- Delivery playbooks that combine **Agile + AI** (prompt libraries, meeting copilots, metrics).
- Working automation examples for **Azure DevOps** (backlog setup, sprint reporting).
- A CI workflow that publishes **weekly status reports** to the repo.
- Templates for user stories, experiment design, and OKRs.

## 🧩 Use-cases
- Stand up a new agile program with **automated cadences** (sprints, PI summaries).
- Auto-generate **velocity & predictability** reports from Azure DevOps Analytics.
- Use **AI prompts** to standardize requirement quality and acceptance criteria.
- Notify teams in Slack/Teams with **automated summaries**.

## 🏁 Quickstart
1. **Create a new repo** on GitHub and push this scaffold (see instructions below).
2. In your repo settings → **Secrets and variables → Actions**, add:
   - `ADO_ORG` (e.g., `https://dev.azure.com/<org>`)
   - `ADO_PROJECT` (project name)
   - `ADO_PAT` (Azure DevOps Personal Access Token)
   - `SLACK_WEBHOOK_URL` (optional, for notifications)
3. Edit `scripts/ado/config.json` with your team settings.
4. Enable **Actions** and let the weekly report workflow run (or trigger manually).

## 📂 Structure
```
.github/workflows/        # CI to publish weekly reports
scripts/                  # Automation scripts (Python)
  ado/                    # Azure DevOps automation
  slack/                  # Slack notifications
guides/                   # Strategy + how-to guides
playbooks/                # Step-by-step runbooks
dashboards/               # Reporting outputs
templates/                # Issue/story/experiment templates
```
 
## 🚀 Common Tasks
- **Create sprints & seed backlog**  
  `python scripts/ado/create_sprint.py --team "Team A" --start 2025-01-06 --length 2w`
- **Generate velocity report**  
  `python scripts/ado/generate_velocity_report.py --team "Team A"`
- **Send Slack summary**  
  `python scripts/slack/notify.py --message "PI Planning complete"`

## 🔐 Security
No secrets are committed. Use **GitHub Actions secrets** or local environment variables.

## 🗺️ Roadmap
- Add Power BI / matplotlib export
- Add Jira adapters
- Add GenAI-assisted **requirements linting**

---

### How to create a new GitHub repo and publish this
```bash
# 1) Create a new repo on GitHub (empty), e.g., agile-with-ai
# 2) Locally:
git init
git remote add origin https://github.com/<you>/agile-with-ai.git
git add .
git commit -m "feat: scaffold agile with AI & automation"
git branch -M main
git push -u origin main
```
