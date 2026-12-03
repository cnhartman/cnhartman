# 2. The Big Picture: What's Actually Happening

If you can edit HTML, you already know how to do the hard part. What Git adds is a **safety layer and a paper trail** on top of that editing process.

## What the tools are

**Git** is the version-control engine. It records every change to your files, who made it, and when, so any earlier version can be restored.

**GitLab** is a website built around Git. It stores the shared copy of your project and adds code review (merge requests), deployment pipelines, and issue tracking. It can be a cloud service or self-hosted. GitHub is a similar service.

**VS Code** (Visual Studio Code) is a free code editor from Microsoft. It's where you edit files on your own computer. It uses Git behind the scenes and gives you buttons for the common Git actions, so you don't always have to type commands.

For a quick one-line fix, the GitLab website alone is enough (see [guide 7](07-using-the-web-interface.md)). For larger edits, work in VS Code.

## Four places at once

Think of your files as living in four places:

```
Your computer (edits)  →  Staged  →  Local save (commit)  →  GitLab (shared)
```

| Place | What it is |
| --- | --- |
| Your computer | The actual files you open and edit in VS Code |
| Staged | A "draft" of what you're about to save. You choose which changes to include |
| Local save (commit) | A permanent snapshot on your machine, with a note describing what changed |
| GitLab | The shared server. Staging and live deployments pull from here |

Every Git command moves your work between these places in one direction. You don't need to memorize this, but it helps when something behaves unexpectedly.

## Branches

A **branch** is a separate line of work. Your edits on a branch don't affect anyone else until you merge them.

- `main` holds what is currently live.
- A **feature branch** is your own workspace for a day's tasks.
- A **release branch** collects everyone's finished work for the day before it goes to staging, then live.

This is what keeps two people from overwriting each other's work.
