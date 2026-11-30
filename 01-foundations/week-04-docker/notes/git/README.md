# Learn Git - Basic understanding and Usecase 
## Day - 22

You team has an existing python health-checking application. You have been assign new task.

**Task:**

```
prepare the existing application for docker containerization without disturbing the existing working version
```

How would you approach this?

You would:
1. Inspect the existing repository.
2. Check the current changes.
3. Create a feature branch.
4. Make your changes.
5. Commit your changes.

Task 1 : 

Inspect your existing git repository

Now we will determine the whether git repository exist or not.

```bash
git status
```

There will be two scenarios:

1. Git repository already exists

example:

```
On branch main
Your branch is up to date with 'origin/main'.
```
2. Git repository does not exists.

example:

```
fatal: not a git repository
```

Three commands useful:

- `git status` - Current repository status
- `git branch` - It shows available local branch
- `git log --oneline -5` - Last five commits

---

Task 2:

Understand Git's three working areas

Git has three working ares:

1. Working directory - Where you modify files
2. Staging area - Where you prepare changes for next commits
3. Repository - Where commited snapshots are stored

Practice below commands:

1. `git add`
2. `git status`
3. `git diff --staged`
4. `git commit -m "test: add Git workflow practice file"`
5. `git log --oneline -5`

---

Taks 3:

Create your week 4 feature branch

Inspect your current branch:

```
git branch --show-current
```

Assuming your main branch is clean and no pending commits.

```
git switch -c feature/week-04-docker
```

What does this mean?

`git switch`: Switches branches.

`-c:` Creates a new branch.

`feature/week-04-docker:` Your branch name.


verify:

```
git branch
```

expected output:

```
* feature/week-04-docker
  main
```

The asterisk identifies your current branch.
Why do we create feature branches?

Imagine your production application is working correctly.

You want to introduce Docker support.

Instead of modifying the main branch directly, you create a separate development branch.

This allows you to:
- Work independently.
- Test your changes.
- Review modifications.
- Merge only after validation.

---

Task 4:

Create a proper .gitignore

This is particualry important for python and docker projects.

We dont want to push any local files, virtual environment, local secrets or generated logs to remote.

Create a file named `.gitignore`:

```git
.gitignore
```

Add:

```

# Python cache
__pycache__/
*.py[cod]

# Virtual environments
.venv/
venv/

# Environment variables and secrets
.env
.env.*
!.env.example

# Testing
.pytest_cache/
.coverage
htmlcov/

# Logs
*.log

# Build artifacts
build/
dist/
*.egg-info/

# IDE
.vscode/

# OS
Thumbs.db
.DS_Store
```

**Important:** If you need to track selected configuration templates, .env.example can be committed, but it must contain placeholders, never actual credentials.

Understand why this matters

Suppose your local project contains:

```
health-checker/
    main.py
    .env
    .venv/
    __pycache__/
```

You generally want git track:

```
main.py
```

But not:

```
.env
.venv/
__pycache__/
```

Otherwise you risk commiting sensitive information or unncessary files

Check:

```
git status
```

Staged:

```
git add .gitignore
```

Commit:

```
git commit -m "chore: add Python project gitignore"
```

---

Task 5:

Practice a real feature development workflow

Create a file :

```
DOCKER_PREPARATION.md
```

```
# Docker Preparation

## Objective

Prepare the Python Health Checker for Docker
containerization.

## Planned activities

- Review application dependencies.
- Validate application startup.
- Identify runtime configuration.
- Prepare Dockerfile.
- Build and test Docker image.

## Current status

Git repository prepared.
Feature branch created.
```

Save the file

Check:

```
git status
```

Inspect the change:

```
git diff
```

stage:
```
git add DOCKER_PREPARATION.MD
```

Inspect staged changes:

```
git diff --staged
```

Commit:

```
git commit -m "docs: prepare health checker for Docker integration"
```

Now inspect your commit history:
```
git log --oneline --graph --all
```

You should see your commits.

---

Task 6 – Understand merging

Now imagine your feature branch is ready and has passed testing.

Switch to your main branch:
```
git switch main
```

If your default branch is master, use:

```
git switch master
```

Merge your feature branch:
```
git merge feature/week-04-docker
```

Check:
```
git log --oneline --graph --all
```

Your changes should now be available in the main branch.

This is a basic local feature-branch workflow. In a team environment, you would normally push the branch and open a pull request for review before merging.