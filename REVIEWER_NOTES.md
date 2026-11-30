# Reviewer Notes

> Observations to start from when a repository that adopted the template fills the reviewer table in `docs/REVIEW_ROUND.md` §2.1. Product behavior changes without notice, so verify it with the version you use. This document is not part of the release artifact and is updated separately from releases. [한국어](./REVIEWER_NOTES.ko.md)

## Observed Behavior

As of 2026-09.

| Reviewer | Observed Characteristics | Rereview Request Method (Official Documentation) |
|---|---|---|
| Codex (`chatgpt-codex-connector`) | Identifies the head through `Reviewed commit:` in the PR review body. Automatic review runs once when the PR is opened in review-requested state, not on every push. It leaves a review body even with no findings. Because inline findings cite `AGENTS.md` line numbers, the Code Review Rules in `AGENTS.md` affect output format | Put exactly `@codex review` in the PR comment body. Acceptance is indicated by an 👀 reaction on the comment. **Do not append anything after `review`** — if another sentence follows `@codex`, Codex may start a cloud task with the PR as context rather than a review, and that task can push to the branch |
| Copilot (`copilot-pull-request-reviewer`) | **Once per PR**, with no head identifier. Low-confidence comments also appear in the collapsed `<details>` section named "Suppressed comments" in the review body | The "Copilot Rereview Command" below. Per-push automation exists only through the repository ruleset option "Review new pushes" |
| Self-hosted GitHub App reviewer (for example, a webhook bot) | Commonly handles the `pull_request` actions opened, reopened, ready_for_review, and synchronize, runs on every push, and records the head in a PR comment marker such as `<!-- <name>:v1 head:<SHA> -->`. Whether it creates one comment per head or overwrites one depends on the bot; record that in the table's `Publication location` column | `automatic on push` — record the trigger event as well. Verify whether it leaves a result when there are no findings; this changes the timeout handling in `docs/REVIEW_ROUND.md` §4 |

- Self-hosted bots and GitHub Actions-based reviewers differ by repository and version. Verify their marker comments and trigger conditions directly.
- Codex and Copilot do not run on every push in their default configuration. A repository with only those reviewers cannot obtain a standing-reviewer result from the second round onward unless `rereview = request`.

## Copilot Rereview Command

`<n>` is the PR number. To use `rereview = request`, copy this command and the acceptance check below into the `Rereview request method` column of the `docs/REVIEW_ROUND.md` §2.1 table. A link to this document alone does not register it.

```bash
gh api graphql \
  -f query='mutation($pr:ID!,$bot:ID!){ requestReviews(input:{pullRequestId:$pr, botIds:[$bot], union:true}) { pullRequest { reviewRequests(first:10) { nodes { requestedReviewer { ... on Bot { login } } } } } } }' \
  -f pr="$(gh pr view <n> --json id --jq .id)" \
  -f bot="BOT_kgDOCnlnWA"
```

- Bot ID `BOT_kgDOCnlnWA` is current as of 2026-09. Verify it again with `gh api users/copilot-pull-request-reviewer%5Bbot%5D --jq .node_id`. Only this REST URL uses `[bot]`.
- Confirm acceptance by checking that GraphQL `Bot.login` in the response's `reviewRequests` is `copilot-pull-request-reviewer` (without `[bot]`).
- Do not use REST `requested_reviewers`, which can be a no-op even with a 200 response.
- Once review begins, the reviewer leaves the request list, so a later `gh pr view` may show an empty list.
