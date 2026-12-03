# 3. One-Time Setup

Do this once. After that, skip to the [daily workflow](04-daily-workflow.md).

## 🔑 Request access

> [!NOTE]
> **Note:** Access requests are usually made by your manager.

Ask your team's admin or lead to:

1. Give you an account on your Git host (for example, `https://gitlab.example.com`).
2. Add you to the project (repository) you'll be editing.
3. Grant permission to push to staging or live, **if** your role needs it. Standard accounts usually don't include deployment permissions.

Include your work email, a brief reason for needing access, and the project name.

## 💻 Install VS Code

VS Code is the editor you'll use. Even if you prefer another editor, using VS Code keeps everyone's setup consistent.

**Mac**

1. Go to <https://code.visualstudio.com> and click **Download**.
2. Open the downloaded `.zip` and drag VS Code into your Applications folder.

**Windows**

1. Go to <https://code.visualstudio.com> and click **Download**.
2. Run the installer. On the "Select Additional Tasks" screen, keep the default checkboxes selected and add any others you like.
3. Click through the remaining prompts and click **Install**.

> [!CAUTION]
> **Stop here.** Don't open VS Code yet. If it launches automatically after installing, close it before moving on.

## 🧰 Install Git

Git is the engine running behind VS Code. You rarely use it directly, but it must be installed and configured.

**Mac**

Open Terminal (Cmd + Space, type "Terminal", press Enter) and run:

```
brew install git
```

If you don't have Homebrew, go to <https://brew.sh> and follow its one-line install first.

**Windows**

1. Go to <https://git-scm.com/install/> and download the Windows installer.
2. Run it. At each prompt, choose the following:

| Prompt | Choose |
| --- | --- |
| Default editor | Use Visual Studio Code as Git's default editor |
| Initial branch name | Let Git decide |
| PATH environment | Git from the command line and also from 3rd-party software |
| SSH executable | Use bundled OpenSSH |
| HTTPS backend | Use the OpenSSL library |
| Line endings | Checkout Windows-style, commit Unix-style line endings |
| Terminal emulator | Use MinTTY |
| Default pull behavior | Fast-forward or merge |
| Credential helper | Git Credential Manager |
| Extra options | Enable file system caching and enable symbolic links |

3. Click **Install**.

### Verify the installation

Open a terminal:

- **Windows:** press Win + R, type `cmd`, press Enter.
- **Mac:** Cmd + Space, type "Terminal", press Enter.

Run:

```
git --version
```

You should see a version number such as `git version 2.44.0`. If you do, Git is installed.

## 📥 Clone the repository

"Cloning" downloads the project files from GitLab onto your computer. You do this once per project.

> [!NOTE]
> **Note:** If your project is split into folders by page type or site section, you may need to clone each one separately. Start with the one you edit most.

1. Go to your project on your Git host, for example `https://gitlab.example.com/team/site-pages`.
2. Click the blue **Code** button and copy the URL under **Clone with HTTPS**. It looks like `https://gitlab.example.com/your-project-name.git`.
3. Open VS Code.
4. Open the terminal inside VS Code with ``Ctrl + ` `` (the backtick key, just below Escape).
5. Type `git clone` followed by the URL you copied:

```
git clone https://gitlab.example.com/your-project-name.git
```

6. Press Enter. When it finishes, the project folder appears in VS Code's Explorer panel on the left.

## 🔐 Create a personal access token

VS Code uses a token to log in to GitLab on your behalf.

1. Log in to GitLab.
2. Click your **profile picture** in the top right corner.
3. Go to **Preferences** (or **Edit Profile**).
4. In the left sidebar, click **Access Tokens**.
5. Click **Add new token** and fill in:
   - **Name:** something recognizable, such as "VS Code".
   - **Expiration date:** how long it should last.
   - **Scopes:** check `read_repository` and `write_repository` at minimum.
6. Click **Create personal access token**.
7. **Copy the token immediately.** GitLab shows it only once.

When VS Code prompts you to log in, paste the token into the **Token** (password) field.

> [!WARNING]
> **Keep your token private.** Treat it like a password. Never paste it into a document, chat, or commit.
