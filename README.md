# 03 - Multi-Job Pipeline

## What This Demonstrates

How to create a pipeline with multiple jobs that run in parallel and in sequence, using the `needs:` keyword to control the flow.

## Pipeline Structure

```
  +--------+     +--------+
  |  Lint  |     |  Test  |     <-- These run IN PARALLEL
  +--------+     +--------+
       \             /
        \           /
         v         v
       +-----------+
       |   Build   |              <-- This runs only AFTER both pass
       +-----------+
```

- **Lint** and **Test** start at the same time (parallel by default)
- **Build** waits for both to finish successfully (`needs: [lint, test]`)
- If either Lint or Test fails, Build is **skipped**

## Key Concepts

| Concept | What It Means |
|---------|---------------|
| Multiple jobs | Each job gets its own fresh runner (VM) |
| Parallel execution | Jobs without `needs:` run simultaneously |
| `needs: [lint, test]` | This job waits for the listed jobs to succeed |
| `name:` on jobs | Gives readable names in the Actions UI |
| Job isolation | Each job starts fresh -- they don't share files |

## Why Parallel Jobs Matter

Running lint and test in parallel saves time. Instead of:

```
lint (30s) --> test (60s) --> build (10s) = 100s total
```

You get:

```
lint (30s) ─┐
            ├──> build (10s) = 70s total
test (60s) ─┘
```

The pipeline is only as slow as its slowest parallel job.

## File Structure

```
.github/
  workflows/
    pipeline.yml        <-- Multi-job workflow
app.py                  <-- String utilities module
test_app.py             <-- Tests for the module
requirements.txt        <-- pytest + ruff dependencies
README.md               <-- This file
```
