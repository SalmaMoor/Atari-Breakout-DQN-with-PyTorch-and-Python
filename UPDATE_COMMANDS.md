# Update an existing GitHub repository

Extract the ZIP outside your existing repository. In Bash, replace OWNER/REPO with the actual GitHub name. This example clones the repository to a temporary directory and copies the package into the clone, preserving its Git history.

```bash
WORK=$(mktemp -d)
unzip "$HOME/Downloads/atari-breakout-dqn-complete.zip" -d "$WORK/package"
gh repo clone SalmaMoor/Atari-Breakout-DQN-with-PyTorch-and-Python "$WORK/repo"
cp -R "$WORK/package/atari-breakout-dqn/." "$WORK/repo/"
cd "$WORK/repo"
git status
git diff
```

After reviewing:

```bash
git add README.md docs/ breakout/ requirements.txt .gitignore UPDATE_COMMANDS.md
git diff --cached --stat
git commit -m "Add original Breakout training figures and updated documentation"
git push
```

If you already have a local clone with work in progress, save or back up those changes first and use that clone instead. This package overwrites matching files. The commands do not delete your GitHub repository.
