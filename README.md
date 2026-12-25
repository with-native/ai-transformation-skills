# AI Transformation Skills

Six skills that turn "we should be doing more with AI" into a plan your CFO, CIO and department heads can check.

They work in Claude Code and other AI tools that support [Agent Skills](https://agentskills.io). There's nothing else to set up. You need no API key, database or connection to your systems.

They're for the people who own the result: COOs, CIOs, CFOs, heads of AI and department heads.

## The six skills

| Skill | Ask something like | What you get |
|---|---|---|
| [`map-department`](skills/map-department/SKILL.md) | "Work out how our finance team actually runs and where AI would fit" | Workflows, waits, handoffs and the steps AI could take on |
| [`pick-first-workflow`](skills/pick-first-workflow/SKILL.md) | "We have ten AI ideas. Which one goes first?" | A priced ranking and one recommendation |
| [`ai-readiness-audit`](skills/ai-readiness-audit/SKILL.md) | "Is our data good enough for this?" | A rating for every input, plus a fix list with owners |
| [`set-approval-rules`](skills/set-approval-rules/SKILL.md) | "What should AI be allowed to do alone?" | What AI decides, what a person signs and how each rule is enforced |
| [`business-case`](skills/business-case/SKILL.md) | "Will this pay for itself?" | One page with full costs, three scenarios and a stop rule |
| [`build-roadmap`](skills/build-roadmap/SKILL.md) | "Turn this into a plan for the year" | 12 months with owners, decision dates and the first 30 days |

Use them in that order, or start with the one you need. Each skill reads what the earlier ones wrote and asks for anything that's missing.

## Install

**Claude Code**

```text
/plugin marketplace add with-native/ai-transformation-skills
/plugin install ai-transformation-skills@with-native
```

**Any other tool that supports Agent Skills**

Download this repo and copy the folders inside `skills/` to the place your tool reads skills from. Each folder works on its own.

Three of the skills include a small Python script for the arithmetic. They need Python 3.10 or later and no extra packages.

## Try it

Put your notes, procedures and exports in a folder, open your AI tool there and ask:

> Read notes.md. Can you work out how my department actually runs and where AI would fit?

The results are saved as plain files in an `ai-transformation/` folder.

To see a full run first, look at the [finance department example](examples/finance-department/). It starts with [messy notes](examples/finance-department/notes.md) and ends with a [12-month roadmap](examples/finance-department/ai-transformation/roadmap.md). The company and its numbers are made up.

## How they work

- **They don't make up numbers.** A missing volume, time or cost is marked as missing, with who could supply it. Judgements, such as a readiness score, are marked as proposed so your team can correct them.
- **Scripts do the sums.** The ranking, the return and the process timings come from tested code. You can open the inputs and change them.
- **They separate cash from staff time.** Freed hours only count when someone can say what the hours will be used for.
- **People keep the important decisions.** Sending to a customer, committing the company and moving money start with a person.
- **They only write files.** Nothing gets sent, and none of your systems are changed.

## What they don't do

- They don't connect to your ERP, CRM or email. They work from the notes and files you give them.
- They don't build or run the AI. They help you decide what to build and what it's allowed to do.
- They don't give legal, security or compliance approval.
- AI can still misread your notes. Have the people who do the work check the results before you act on them.

Your AI tool sees whatever you give it. Take out customer names, employee names, account numbers and passwords first, and check your company's rules on using the tool.

## Go further

- **Keep what you learn.** [Company Brain](https://github.com/with-native/company-brain) is our open source template for storing how a company works, so people and AI agents read from the same pages.
- **Read the method.** The skills are based on our free guides: the [AI Transformation Roadmap](https://withnative.com/ai-transformation-roadmap), [Department ROI Map](https://withnative.com/department-roi-map), [AI Audit for COOs](https://withnative.com/ai-audit-for-coos), [AI Roadmap Playbook for CIOs](https://withnative.com/ai-roadmap-playbook-for-cios) and [Head of AI Playbook](https://withnative.com/head-of-ai-playbook).

## About Native

[Native](https://withnative.com) is an enterprise AI transformation partner. We map how a company works, rebuild its workflows around AI and run them in production, one department at a time. We've done more than 500 successful AI deployments, from public enterprises to PE-backed companies.

If you'd like help with yours, [book a call](https://cal.com/team/withnative/discovery-call).

## Contributing and licence

See [CONTRIBUTING](.github/CONTRIBUTING.md) to report a problem or suggest a change. Released under the [MIT License](LICENSE). Some parts were adapted from other open source projects, credited in [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md).
