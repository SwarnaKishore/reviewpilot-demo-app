# Demo Pull Request

This folder contains a patch for creating a controlled pull request that ReviewPilot can inspect.

The patch introduces a profile lookup change with:

- SQL injection
- missing authorization
- token logging
- returning secret fields
- removed regression test coverage

## Create Baseline

From the repository root:

```bash
git init
git add .
git commit -m "Add safe profile service baseline"
git branch -M main
```

## Create Vulnerable Branch

```bash
git checkout -b vulnerable-profile-endpoint
git apply demo-pr/vulnerable-change.patch
git add .
git commit -m "Add profile lookup endpoint"
```

Push this repo to GitHub and open a PR from `vulnerable-profile-endpoint` into `main`.

Use that PR URL in ReviewPilot Pull Request mode.
