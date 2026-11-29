# 리뷰어 관찰 기록

> 템플릿을 적용한 저장소가 `docs/REVIEW_ROUND.md` §2.1의 리뷰어 표를 채울 때 조사 시작점으로 쓰는 기록입니다. 제품 동작은 예고 없이 바뀌므로 사용 중인 버전에서 직접 확인하세요. 이 문서는 배포 artifact에 들어가지 않고 release와 따로 고칩니다. [English](./REVIEWER_NOTES.md)

## 관찰된 동작

2026-09 기준입니다.

| 리뷰어 | 관찰된 특성 | 재리뷰 요청 방법 (공식 문서 기준) |
|---|---|---|
| Codex (`chatgpt-codex-connector`) | PR review 본문의 `Reviewed commit:`으로 head 식별. 자동 리뷰는 PR이 리뷰 요청 상태로 열릴 때 1회이며 push마다 돌지 않습니다. 지적이 없어도 본문은 남깁니다. 인라인 finding에 `AGENTS.md` 줄 번호를 인용하므로 `AGENTS.md`의 Code Review Rules가 출력 형식에 영향을 줍니다 | PR 댓글 본문을 정확히 `@codex review`로. 접수 확인은 댓글에 붙는 👀 반응. **`review` 뒤에 다른 말을 붙이지 마세요** — `@codex`에 다른 문장이 이어지면 리뷰가 아니라 PR을 컨텍스트로 한 클라우드 태스크가 시작되어 branch에 push할 수 있습니다 |
| Copilot (`copilot-pull-request-reviewer`) | **PR당 1회**, head 표시 없음. 저신뢰 코멘트는 review 본문의 접힌 `<details>` "Suppressed comments"에도 있습니다 | 아래 「Copilot 재요청 명령」. push마다 자동은 repository ruleset의 "Review new pushes"만 |
| 자체 호스팅 GitHub App 리뷰어 (예: webhook 기반 봇) | `pull_request`의 opened·reopened·ready_for_review·synchronize를 받아 push마다 돌고, PR 코멘트에 `<!-- <이름>:v1 head:<SHA> -->` 같은 마커 주석으로 head를 남기는 구성이 일반적입니다. head마다 새 코멘트인지 하나를 덮어쓰는지는 봇마다 다르므로 표의 `게시 위치`에 적으세요 | `push 자동` — 트리거 이벤트를 함께 적습니다. 문제가 없을 때도 결과를 남기는지 확인하세요. `docs/REVIEW_ROUND.md` §4의 타임아웃 처리가 달라집니다 |

- 자체 호스팅 봇이나 GitHub Actions 기반 리뷰어는 저장소·버전마다 다르므로 마커 주석과 트리거 조건을 직접 확인해 적으세요.
- Codex와 Copilot은 기본 구성에서 push마다 돌지 않습니다. 이들만 등록된 저장소는 `rereview = request`가 아니면 2라운드부터 상시 리뷰어의 결과를 받을 수 없습니다.

## Copilot 재요청 명령

`<n>`은 PR 번호입니다. `rereview = request`로 쓰려면 이 명령과 아래 접수 확인 방법을 `docs/REVIEW_ROUND.md` §2.1 표의 `재리뷰 요청 방법` 칸에 옮겨 적으세요. 이 문서를 가리키는 링크만으로는 등록한 것이 아닙니다.

```bash
gh api graphql \
  -f query='mutation($pr:ID!,$bot:ID!){ requestReviews(input:{pullRequestId:$pr, botIds:[$bot], union:true}) { pullRequest { reviewRequests(first:10) { nodes { requestedReviewer { ... on Bot { login } } } } } } }' \
  -f pr="$(gh pr view <n> --json id --jq .id)" \
  -f bot="BOT_kgDOCnlnWA"
```

- bot id `BOT_kgDOCnlnWA`는 2026-09 기준입니다. `gh api users/copilot-pull-request-reviewer%5Bbot%5D --jq .node_id`로 다시 확인하세요. 이 REST URL만 `[bot]`을 씁니다.
- 접수 확인은 응답 `reviewRequests`의 GraphQL `Bot.login`이 `copilot-pull-request-reviewer`인지 봅니다(`[bot]` 없음).
- REST `requested_reviewers`는 200이어도 no-op일 수 있어 쓰지 마세요.
- 리뷰가 시작되면 요청 목록에서 빠지므로 뒤늦은 `gh pr view`는 비어 있을 수 있습니다.
