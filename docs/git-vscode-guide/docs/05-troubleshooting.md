# 5. Troubleshooting: When Things Go Wrong

## ❓ "I edited a file and now I want to undo everything"

- **Before staging:** in the Source Control panel, right-click the file and choose **Discard Changes**. This restores the file to how it was before you touched it. **There is no undo after this**, so be certain.
- **After staging, before committing:** click the **−** icon next to the file in **Staged Changes** to unstage it, then discard as above.
- **After committing:** see the next item.

## ❓ "I committed something I shouldn't have"

If you haven't pushed yet, run this in the terminal:

```
git reset --soft HEAD~1
```

This undoes the commit but leaves your files and staged changes intact. Fix what you need, then commit again.

If you've already pushed, **don't try to rewrite history**. It causes problems for everyone else on the project. Make a new commit that corrects the error and push that.

> [!CAUTION]
> If you committed a password, token, or other secret, treat it as exposed. Revoke it and generate a new one, and tell your admin.

## ❓ "My push was rejected"

This almost always means someone else pushed to the same branch while you were working. Pull first:

```
git pull
```

Then push again. If the pull succeeds cleanly, your push goes through.

## ❓ "I got a merge conflict"

A conflict happens when two people changed the same part of the same file. Git marks both versions in the file and asks you to choose. VS Code highlights the conflicting sections:

```
<<<<<<< HEAD
Your version of the line
=======
Their version of the line
>>>>>>> branch-name
```

Read both versions and decide which is correct, or combine them if both changes need to stay. Delete the `<<<<<<<`, `=======`, and `>>>>>>>` markers and the version you're discarding. Save the file, then stage and commit.

> [!WARNING]
> **On this team:** conflict resolution is the reviewer's responsibility. If you hit a conflict while merging your feature branch into the release branch, flag it to the reviewer. Never overwrite someone else's content without checking with them first.

## ❓ "Something is wrong on staging and needs to be fixed"

Don't push to live. Go back to the relevant feature branch, make the fix, commit, push, and merge into the release branch again. Re-push to staging and re-check before continuing.

If it can't be resolved before the end of the day, **hold the release**. Don't push a broken update to live.

## ❓ "Something went wrong on live"

If a problem is caught after the live push, **don't merge back into `main` yet**. Decide whether it can be fixed quickly:

- **Quick fix:** create a hotfix branch from `main`, make the correction, push to staging, verify, push to live, then merge the hotfix branch into `main`.
- **Can't fix quickly:** coordinate with a lead to roll back the deployment.

## ❓ "Content I pushed earlier is gone"

This is almost always a stale `main` problem. Someone created a branch from `main` before the previous release was merged back into it, so their push overwrote earlier changes.

The fix going forward: **always merge back to `main` immediately after every live push**, and make sure everyone pulls a fresh `main` before starting the next day's work.

If content is missing right now, check the commit history on GitLab to find the last version where it was present, and restore it manually.

## ❓ "I'm not sure which branch I'm on"

The current branch name is always shown in the **bottom-left corner of VS Code**. Click it to switch branches or create a new one.

You can also run this in the terminal. The branch with a `*` next to it is your current one:

```
git branch
```

## ❓ "I accidentally edited files on `main` instead of a branch"

**Don't commit yet.** Create the branch you meant to be on:

```
git checkout -b feature/MMDDYYYY-initials
```

Your uncommitted edits carry over automatically. Then stage and commit as normal.

## ❓ "VS Code isn't recognizing Git, or Git commands aren't working"

Run `git --version` in the terminal. If you don't see a version number, Git isn't installed correctly.

If Git is installed but VS Code doesn't see it, **close VS Code completely and reopen it**. VS Code reads the Git path at startup and won't notice a new install until it restarts.
