# Git and VS Code for Content Teams

A plain-language guide for web content teams moving from editing files directly on a server (FTP, a CMS file editor, shared drives) to a Git-based workflow with VS Code, GitLab (or any Git host), and a staging-then-live release process.

I wrote the original version of this guide when rolling out Git for an online production team. This is a generalized version: every project name, URL, person, and internal tool has been replaced with neutral examples, so it works as a template for any team.

## Who it's for

People who can already edit HTML and CSS but have never used version control. The guide explains what Git is doing in everyday terms, then walks through the daily routine step by step. It also covers what to do when something goes wrong, which is where most new Git users get stuck.

## What's inside

| Guide | What it covers |
| --- | --- |
| [1. Quick reference](docs/01-quick-reference.md) | The whole daily routine on one page |
| [2. The big picture](docs/02-big-picture.md) | What Git is actually doing, in plain language |
| [3. One-time setup](docs/03-setup.md) | Access, VS Code, Git, cloning a repo, access tokens |
| [4. Daily workflow](docs/04-daily-workflow.md) | Branching, editing, committing, and merging each day, plus the reviewer's steps for staging, live, and keeping `main` current |
| [5. Troubleshooting](docs/05-troubleshooting.md) | Undoing mistakes, conflicts, rejected pushes, stale `main` |
| [6. Command reference](docs/06-commands.md) | Common Git commands and what they do |
| [7. Using the GitLab web interface](docs/07-using-the-web-interface.md) | The same workflow without a local editor, for small edits |

## The workflow in brief

1. Each person works in their own **feature branch** (`feature/MMDDYYYY-initials`).
2. At a set time each afternoon, everyone merges into one shared **release branch** (`release/MMDDYYYY`).
3. A designated **reviewer** resolves conflicts, pushes the release branch to **staging**, and checks it.
4. If staging looks right, the reviewer pushes to **live**, verifies, and **immediately merges the release into `main`**.
5. Everyone pulls the fresh `main` before starting new work.

The most common cause of lost content on a shared team is starting from an out-of-date `main`. Steps 4 and 5 exist to prevent that.

## Adapting it for your team

This guide assumes a specific, fairly structured process. Change these to fit your team:

- **Cutoff time.** The guide uses 3 PM as an example. Use whatever your team agrees on.
- **Branch names.** The `feature/MMDDYYYY-initials` and `release/MMDDYYYY` conventions are examples.
- **Default branch.** It uses `main`. If your repo uses `master`, substitute it throughout.
- **Reviewer role.** The guide has one rotating reviewer who owns conflicts and deployment. Smaller teams may not need that.
- **Deployment.** It assumes a pipeline with separate staging and live steps. Adjust for your host.

## Notes

- Replace the example URLs, such as `https://gitlab.example.com`, with your own.
- The guide is written for GitLab but nearly all of it applies to GitHub, with different button names. GitLab calls them merge requests; GitHub calls them pull requests.
