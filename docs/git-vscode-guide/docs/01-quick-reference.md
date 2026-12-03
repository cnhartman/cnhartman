# 1. Quick Reference

The whole routine on one page. Details are in the later guides.

## 🌅 Start of day (everyone)

| Step | Action | Command |
| --- | --- | --- |
| 1 | Switch to the `main` branch | `git checkout main` |
| 2 | Download the latest changes | `git pull` |
| 3 | Create your feature branch | `git checkout -b feature/MMDDYYYY-initials` |

## 💻 Throughout the day (everyone)

| Step | Action | Command |
| --- | --- | --- |
| 1 | Select the files to include in the save (the period means "all") | `git add .` |
| 2 | Save changes locally | `git commit -m "brief description of what changed"` |

Commit each time you finish a task. Don't wait until the end of the day.

## 🕒 At the cutoff time, for example 3 PM (everyone): merge into the release branch

| Step | Action | Command |
| --- | --- | --- |
| 1 | Upload your changes | `git push origin feature/MMDDYYYY-initials` |
| 2 | Switch to today's release branch | `git checkout release/MMDDYYYY` |
| 3 | Download the latest release branch | `git pull` |
| 4 | Merge your feature branch into the release branch | `git merge feature/MMDDYYYY-initials` |
| 5 | Upload the release branch | `git push origin release/MMDDYYYY` |

If Git reports a conflict, stop and tell the reviewer. Don't resolve it yourself.

## ✅ After live is confirmed (reviewer): merge the release into `main`

| Step | Action | Command |
| --- | --- | --- |
| 1 | Switch to `main` | `git checkout main` |
| 2 | Download the latest changes | `git pull` |
| 3 | Merge the release branch | `git merge release/MMDDYYYY` |
| 4 | Upload `main` | `git push origin main` |
| 5 | Tell the team | "Live is confirmed. Pull the latest `main` before starting new work." |
