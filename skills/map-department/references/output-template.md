# Output template

```markdown
# <Department>: how the work moves

Mapped on <date> from <sources: interviews, reports, procedures>. Status: draft, not yet confirmed by <role>.

## What this department owns

- **Owner:** <role>
- **Responsible for:** <result>
- **Systems:** <system: what it's used for>

## Workflows

| Workflow | Starts when | Done when | Items a month | Minutes each | Where the number came from |
|---|---|---|---|---|---|

## Closer look: <workflow>

<output of analyze_process.py>

### Sorting the steps

| # | Step | Call | Why |
|---|---|---|---|

### Where AI fits

| Field | |
|---|---|
| Trigger | |
| Inputs | |
| What it does | |
| System written to | |
| Human approval point | |
| When to stop and ask | |
| Done when | |

### Exceptions

| Case | How often | What people do today |
|---|---|---|

## What the map shows

1. <the three findings that matter most>

## Still to confirm

| Question | Who can answer |
|---|---|
```

If the company uses [Company Brain](https://github.com/with-native/company-brain), offer to split this into its `departments/<department>/` pages. The boundary fields above use the same names.
