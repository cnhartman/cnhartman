# 4. Daily Workflow

This is the routine for every content update, from receiving a request to getting it live.

## 🗓️ How the day works

- Each person creates their own **feature branch**: `feature/MMDDYYYY-initials`.
- There is **one shared release branch** for the day: `release/MMDDYYYY` (no initials).
- Everyone works in their own feature branch throughout the day.
- At the cutoff time (for example, 3 to 4 PM), everyone merges their feature branch into the release branch. **No one pushes to staging themselves.**
- Requests that arrive after the cutoff wait until the next business day.
- A designated **reviewer** resolves conflicts and is the only person who pushes to staging.
- The reviewer checks the staging site. If something is wrong, there is still time to fix or roll back before the end of the day.
- Once staging is confirmed, the reviewer pushes to live, verifies it, and **immediately merges the release into `main`**.
- The reviewer notifies the team, and everyone pulls fresh files from `main`.

| Time | Who | What |
| --- | --- | --- |
| Start of day | Everyone | Pull latest `main`, create feature branch |
| Throughout the day | Everyone | Edit files, commit as tasks are finished, stay on your feature branch |
| Cutoff (3 to 4 PM) | Everyone | Merge feature branch into the shared release branch |
| Cutoff (3 to 4 PM) | Reviewer | Resolve conflicts, push to staging |
| After staging push | Reviewer | Check the staging site |
| Before end of day | Reviewer | Push to live, verify, merge release into `main` |
| End of day or start of next | Everyone | Pull latest `main` |

## 1️⃣ Step 1: Pull the latest files

Before touching anything, pull the latest `main`. This is the current version of the live site, including yesterday's changes.

In VS Code:

1. Click the **Source Control** icon in the left sidebar (a branching path: three dots joined by lines).
2. Click the **···** menu at the top of the panel, then **Pull**.

You can also click the **sync icon** in the bottom-left status bar.

> [!WARNING]
> **Why this matters.** If `main` wasn't updated after yesterday's live push, you start from a stale version that's missing recent changes. This is the most common cause of content disappearing after a push.

## 2️⃣ Step 2: Create a branch for your update

### Feature branch (everyone)

A feature branch is your own isolated workspace. Name it with today's date and your initials.

In the VS Code terminal, run these three commands in order:

```
git checkout main
git pull
git checkout -b feature/MMDDYYYY-initials
```

For example, if your initials are CH and today is June 24, 2026:

```
git checkout -b feature/06242026-ch
```

The branch name in the bottom-left corner of VS Code updates to show you're on your new branch.

### Release branch (one person creates it, once a day)

If today's release branch doesn't exist yet, create it. Use the date only, with no initials, because the whole team shares it:

```
git checkout -b release/MMDDYYYY
```

For example: `git checkout -b release/06262026`

> [!NOTE]
> Each repository has its own feature and release branches. You don't need to put the repository name in the branch name.

## 3️⃣ Step 3: Do your work

- Open files from the **Explorer** panel and make your changes, as you would in any HTML file.
- Save as you go (`Ctrl + S` on Windows, `Cmd + S` on Mac).
- VS Code highlights changes along the left edge of the file:
  - **Green:** new content
  - **Blue:** modified lines
  - **Red triangle:** deleted lines

  This is only a visual guide and changes nothing.

> [!TIP]
> **Tip.** Keep the source document (for example, a Word file from an editor) open next to VS Code. Copy text into the matching HTML tags and format as needed.

### Commit as you finish each task

Don't wait until the cutoff to commit. Each commit saves a snapshot of your work locally.

1. In the **Source Control** panel, your changed files appear under **Changes**.
2. Click the **+** icon next to each file, or the **+** next to **Changes** to stage everything.
3. Type a short description of what changed, such as `Updated credit hours for June module` or `Fixed broken link in sidebar`.
4. Click the **checkmark (✓)** button, or press `Ctrl + Enter` (Windows) or `Cmd + Enter` (Mac).

> [!IMPORTANT]
> **Stay on your feature branch until the cutoff.** Even if you finish early, don't merge yet. New tasks can arrive during the day, and everything should reach the reviewer in one clean handoff.

## 4️⃣ Step 4: Merge into the release branch

At the cutoff time, push your feature branch, then merge it into the shared release branch.

Push your feature branch first:

```
git push origin feature/MMDDYYYY-initials
```

Then merge:

```
git checkout release/MMDDYYYY
git pull
git merge feature/MMDDYYYY-initials
git push origin release/MMDDYYYY
```

> [!WARNING]
> **If Git reports a conflict, don't resolve it yourself.** Flag it to the reviewer. Conflict resolution is their responsibility.

---

## Reviewer steps: release and merge to `main`

These steps are performed by the **reviewer**, a role that rotates among team members, and by a lead or manager for the morning check.

### 5️⃣ Step 5: Resolve conflicts and push to staging (reviewer)

#### Resolve any conflicts

1. Pull the release branch and check for conflicts.
2. If there are any, resolve them **with the people whose changes are involved**. Don't overwrite content you didn't write without checking first.

#### Push to staging

1. Go to your Git host, for example `https://gitlab.example.com`.
2. Click the yellow banner to create a **Merge Request** for the release branch.
3. Set the **target branch** to the staging branch.
4. Add a description summarizing the day's changes.
5. Assign yourself as reviewer.
6. Click **Create Merge Request**, then merge it.

Your changes now appear on the staging site.

### 6️⃣ Step 6: Check the staging site (reviewer)

Go through every change in the release and confirm it looks correct on staging. This is the last chance to catch errors before they go live.

**If something needs fixing:**

1. Go back to the relevant feature branch, make the correction, commit, push, and merge into the release branch again.
2. Re-push to staging. The existing Merge Request updates automatically, so you don't need a new one.

**If something can't be fixed before the end of the day:** don't push to live. It's better to hold the release than to push a broken update.

### 7️⃣ Step 7: Push to live (reviewer)

Once staging is confirmed:

1. Open a Merge Request from the release branch into `main`.
2. Merge it.
3. **Immediately verify the live site.** Check every change that was included.

> [!CAUTION]
> **Deployment permissions are limited on purpose.** An accidental push to `main` affects every user on the live site immediately. If you don't have live permissions, hand off to a lead at this step.

### 8️⃣ Step 8: Merge the release into `main` (reviewer)

Do this right after the live push is verified. Don't skip it.

```
git checkout main
git pull
git merge release/MMDDYYYY
git push origin main
```

Then notify the team:

> "Live push is confirmed. Please pull the latest `main` before starting any new work."

> [!WARNING]
> **Why this is critical.** Anyone who branches from a stale `main` is missing the latest live changes. On a team updating the same files every day, a stale `main` is the most common reason content disappears: one person's push overwrites another's because both started from an outdated copy.

---

### ☀️ Morning check and post-push: keeping `main` current

A **lead or manager** does this every morning before the team starts, and immediately after every live push. The goal is to confirm that `main` always reflects what is currently live.

#### For each project

**1. Check for recent pipeline activity.** Open the project and click **Pipelines**. If there are no merges from today, move to the next project. If there are, continue.

**2. Confirm the merge went live.** Check whether today's merges were pushed to the live environment.

> [!NOTE]
> If a merge isn't live, investigate before continuing. If it's held because it hasn't been approved to go live, it **still needs to be merged into `main`**. The rest of the team needs that code in their branches even if it isn't deployed.

**3. Open a new merge request.** Click **Merge Requests**, then **New Merge Request**.

**4. Set source and target.**

- **Source branch:** the latest live release branch
- **Target branch:** `main`

Click **Compare Branches and Continue**.

**5. Squash commits and create the request.** Scroll down, check **Squash Commits**, then click **Create Merge Request**.

**6. Merge.** Click **Merge**.

#### After merging: sync in VS Code

Once `main` is updated, everyone who uses those repositories must pull the latest code. As the lead, notify the team. As a team member, do this every morning without exception.

For each project folder:

1. Open VS Code.
2. Click the **Source Control** icon in the left sidebar.
3. Next to each merged project folder, click the **Synchronize Changes** icon.

> [!WARNING]
> Skipping this step is the most common cause of content being overwritten or disappearing after a push.
