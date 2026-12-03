# 7. Using the GitLab Web Interface

For small edits you can work entirely in the browser, with no local setup. The branching rules are the same as in the [daily workflow](04-daily-workflow.md).

## Contents

- [Find the repository](#find-the-repository)
- [Create a feature branch](#create-a-feature-branch)
- [Create a release branch](#create-a-release-branch)
- [Edit a file and commit](#edit-a-file-and-commit)
- [Merge the feature branch into the release branch](#merge-the-feature-branch-into-the-release-branch)
- [Push to staging](#push-to-staging)
- [Push live](#push-live)
- [Test files that only go to staging](#test-files-that-only-go-to-staging)

## Find the repository

1. Go to your Git host, for example `https://gitlab.example.com`, and log in. If you don't have a login, speak with your manager.
2. Click **Groups** to find the repositories you have access to.
3. Open your project by expanding the groups in order, for example **Example Org → Team → Site Pages**.
4. Open the folder for the site section you need to edit. You may need to click the folder name more than once to drill in.

## Create a feature branch

1. Click the **plus sign (+)**, then **New Branch**.
2. Name it `feature/MMDDYYYY-initials`, for example `feature/03312026-ch`.
3. Click **Create branch**.

## Create a release branch

If one doesn't already exist for today:

1. Click the **plus sign (+)**, then **New Branch**.
2. Name it `release/MMDDYYYY`, for example `release/03312026`.
3. Click **Create branch**.

## Edit a file and commit

1. Check the branch indicated in the drop-down. If it isn't the feature branch you created, open the drop-down and select it.
2. Branches apply to the whole repository, so GitLab moves you back to the parent folder. Click through the folders again and open the file you want.
3. Click **Edit**, then **Edit single file**.
4. Make your changes, then click **Commit changes**.
5. In the pop-up, confirm the commit is going to the **feature** branch, then click **Commit changes**.

## Merge the feature branch into the release branch

1. After the commit succeeds, click **Create merge request**.
2. Check the **target branch**. If it isn't your release branch, click **Change branches**, open the drop-down under "Target branch", select the release branch, and click **Compare branches and continue**.
3. Add a comment describing your changes.
4. Optional: select a reviewer. This is a review of the code changes, not of the website.
5. Click **Create merge request**.
6. If you've made other changes on this feature branch before, check **Squash commits**. Otherwise just click **Merge**.
7. Wait for the "passed" message, then in the left navigation wait for the **Merge requests** count to return to 0.

## Push to staging

1. In the left navigation, go to **Build → Pipelines**.
2. Under your merge request, click the second-to-last arrow in the pipeline.
3. In the pop-up, click the **play** button next to the staging job.
4. A pause symbol (⏸) and a cancel option appear while it runs. You can use them to stop the process.
5. When the deployment finishes, the arrow turns into a checkmark.

> [!TIP]
> **Tip.** Hover over **Pipelines** in the navigation and click the pin icon to add it to your quick links.

## Push live

Only do this after staging is checked and confirmed.

1. Go to **Build → Pipelines**.
2. Click the last arrow in the list.
3. In the pop-up, click the **play** button.
4. When the push is complete, all arrows show checkmarks.

After the live push, merge the release into `main` as described in the [reviewer steps of the daily workflow](04-daily-workflow.md#reviewer-steps-release-and-merge-to-main).

## Test files that only go to staging

Don't add test files to a normal branch. Use dedicated testing branches:

- `feature/testing-initials`
- `release/testing-initials`

For example, `feature/testing-ch` and `release/testing-ch`.

1. Click the **plus sign (+)**.
2. If the file is already on your computer, click **Upload file**, then drop the file or click **upload** to find it.
3. Optional: add a message describing the file's purpose.
4. Double-check the branch name. Changes should always go to the **feature** branch.
5. Click **Commit changes**.
