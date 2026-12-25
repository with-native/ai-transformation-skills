# What to count

## Costs

| Cost | Where to get it | Often missed |
|---|---|---|
| Build and connection to your systems | A written quote, or your team's time at loaded cost | Your own team's time |
| Software licences | Vendor quote | The price after the first year |
| AI model usage | Volume x price for each item, from a test on real items | Retries and long documents |
| **Review time** | Minutes a person spends on each item AI handles | Usually left out completely |
| Maintenance and support | Quote, or a named person's time | Rules and systems change every year |
| Training and rollout | Hours x people x loaded cost | A slower first month |
| Security and privacy review | IT or legal | Its effect on the start date |

## Value

| Value | Count it when |
|---|---|
| Hours freed | Someone can name what the hours will be used for |
| Cash | Finance agrees with how it was worked out |
| Mistakes avoided | You know how often they happen and what one costs |

Leave out "better decisions", "strategic value" and anything else nobody can measure. Mention them in one line under the table if they matter to the decision.

## Fields in the case file

| Field | Meaning |
|---|---|
| `ai_share` | Share of items AI can finish once everyone uses it, 0 to 1 |
| `freed_hours_used` | Share of freed hours with a named use, 0 to 1 |
| `review_minutes_each` | Review minutes for each item AI handles |
| `cash_year` | Dollars a year once everyone uses it |
| `errors_avoided_year` | Dollars a year of mistakes avoided once everyone uses it |
| `adoption` | 12 monthly values, 0 to 1 |

Don't take review time off `minutes_each`. The script subtracts it as a cost.
