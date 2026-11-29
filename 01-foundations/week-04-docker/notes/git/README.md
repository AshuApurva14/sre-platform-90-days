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



