# Git deploy pipeline

## The flow

```
dev  ◄─────────────────────────────────┐
 └── feature/your-feature              │
          │                            │
          ▼                            │
    deploy.sh → test on server         │
          │                            │
   ┌──────┴──────┐                     │
   │             │                     │
 FAIL           PASS                   │
   │             │                     │
 fix &      PR → dev ──────────────────┘
redeploy         │
            merged ✓
```

**Rule:** Never push directly to `dev`. Always open a PR from your feature branch.

---

## Commands, step by step

### 1. Start a new feature

```bash
git checkout dev
git pull origin dev
git checkout -b <story-id>-<story-name>
```

### 2. Develop and commit

```bash
git add .
git commit -m "<describe what you did>"
```

### 3. Deploy to server for testing

```bash
./deploy.sh <code language> "<files to deploy>"
```
Verify everything works on the server. If something is broken, fix it, commit, and run `deploy.sh` again.

### 4. Once tests pass — open a PR to dev
```bash
git push origin <feature-branch>
```

- Go to the repo on GitHub
- Open a pull request: `feature-branch` → `dev`
- Add a description of what changed
- Request a review
- Set assigned reviewer
