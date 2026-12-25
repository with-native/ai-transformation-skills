# Filling in the sheet

| Column | What goes in it |
|---|---|
| `workflow` | A name the team would use |
| `owner` | The role accountable for the result |
| `volume_month` | Items a month, from a system report where possible |
| `minutes_each` | Hands-on minutes for one item, not counting waiting |
| `ai_share` | The share of that work AI could finish, 0 to 1. Rules-heavy work is often 0.5 to 0.85. Doubt anyone who says 1 |
| `cost_per_hour` | Loaded cost. Salary x 1.3 to 1.4 is a common starting point. Agree it with finance |
| `cash_year` | Money collected sooner, recovered or no longer spent, in dollars a year. Enter 0 if there is none |
| `error_rate` | Share of items that go wrong today, 0 to 1 |
| `cost_per_error` | What it costs to put one mistake right |
| `share_prevented` | Share of those mistakes AI would stop, 0 to 1 |

An empty `cash_year` or error column means "not counted", and the ranking says so. An empty volume, minutes, share, cost or score means the row isn't ranked.

Don't count the same money twice. If the cost of fixing an error is mostly staff time that's already in `minutes_each`, leave it out of `cost_per_error`.

## Readiness, scored 1 to 5

| Column | 1 | 3 | 5 | Who scores it |
|---|---|---|---|---|
| `rules` | Mostly judgment nobody has written down | About half follows written rules | Almost everything follows written rules | The people doing the work |
| `inputs` | Phone calls, handwriting, long email threads | PDFs and emails in a few formats | Forms, or records already in a system | The people doing the work |
| `access` | Manual exports only | AI could read the data, writing back needs IT work | Approved read and write access | IT |
| `owner_score` | Nobody owns it, or the owner is against it | An owner with other priorities this quarter | A named owner who asked for it | Department head |
| `exceptions` | Most items are exceptions | About one in five | Rare and easy to spot | Department head |

## The four groups

| Group | Meaning | What to do |
|---|---|---|
| **Build now** | High value and ready | Choose the first build here |
| **Fix access first** | High value, not ready. The blocker is whichever score is low, so it can be rules, inputs or ownership as well as access | Start the fixes now, for the second build |
| **Quick win** | Smaller and ready | Do it when it can reuse what the first build set up |
| **Park** | Smaller and not ready | Look again next year |
