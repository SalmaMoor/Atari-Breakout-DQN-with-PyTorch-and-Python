# Upload or update this repository

Extract this ZIP outside any existing repository. In Bash, replace the path with the extracted folder's actual location.

## New GitHub repository

```bash
cd "/path/to/extracted/atari-breakout-dqn"
git init -b main
git add .
git diff --cached --stat
git commit -m "Add Atari Breakout DQN project"
gh auth login
gh repo create atari-breakout-dqn --private --source=. --push
```

Use `--public` instead of `--private` if you intend to publish it for recruiters and have permission to share the course demonstration.

## Existing GitHub repository

Back up local edits first. Extract this ZIP outside the existing repository and replace the paths below. Matching files are overwritten, while the existing .git directory is preserved.

```bash
SOURCE="/path/to/extracted/atari-breakout-dqn"
REPO="/path/to/existing/atari-breakout-dqn"
git -C "$REPO" status
cp -R "$SOURCE"/. "$REPO"/
git -C "$REPO" status
git -C "$REPO" diff
```

After reviewing:

```bash
git -C "$REPO" add .
git -C "$REPO" diff --cached --stat
git -C "$REPO" commit -m "Update Atari Breakout DQN project"
git -C "$REPO" push
```
