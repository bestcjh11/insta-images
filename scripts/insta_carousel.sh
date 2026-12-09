#!/usr/bin/env bash
# 사용법: [IG_USER=<계정ID>] scripts/insta_carousel.sh <캡션.txt> <이미지1.jpg> <이미지2.jpg> [... 최대 10장]
# 사용자가 게시를 승인한 뒤에만 실행합니다. 여러 장을 캐러셀(넘겨보기) 게시물 하나로 올립니다.
# tmp-post 브랜치에 사진들을 잠깐 올리고, 게시 후(실패해도) 바로 지우는 커밋을 올립니다.
set -euo pipefail
CAPTION_FILE="$1"; shift
[ "$#" -ge 2 ] && [ "$#" -le 10 ] || { echo "이미지는 2~10장"; exit 1; }
IG_USER="${IG_USER:-17841457133848153}"
API="https://graph.facebook.com/v21.0"
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
BR="tmp-post"

export GIT_AUTHOR_NAME=bestcjh11 GIT_AUTHOR_EMAIL=bestcjh11@users.noreply.github.com GIT_COMMITTER_NAME=bestcjh11 GIT_COMMITTER_EMAIL=bestcjh11@users.noreply.github.com
ABS=(); for f in "$@"; do ABS+=("$(cd "$(dirname "$f")" && pwd)/$(basename "$f")"); done
cd "$REPO_DIR"
PARENT=""
if git fetch -q --depth=1 origin "$BR" 2>/dev/null; then PARENT="-p $(git rev-parse FETCH_HEAD)"; fi
ENTRIES=""; NAMES=(); i=1
for f in "${ABS[@]}"; do
  B=$(git hash-object -w "$f"); N="post$i.jpg"; NAMES+=("$N")
  ENTRIES+=$(printf '100644 blob %s\t%s\n' "$B" "$N")$'\n'; i=$((i+1))
done
TREE=$(printf '%s' "$ENTRIES" | git mktree)
COMMIT=$(git commit-tree "$TREE" $PARENT -m "temp images for instagram carousel")
git push -q origin "$COMMIT:refs/heads/$BR"

cleanup() {
  EMPTY=$(git mktree </dev/null)
  C2=$(git commit-tree "$EMPTY" -p "$COMMIT" -m "remove temp images")
  git push -q origin "$C2:refs/heads/$BR" && echo "GitHub 사진 삭제 완료 (tmp-post 브랜치에서 제거)" || echo "경고: GitHub 사진 삭제 실패"
}
trap cleanup EXIT

jid() { python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or sys.exit("error: "+json.dumps(d,ensure_ascii=False)))'; }
wait_ready() {
  for _ in $(seq 1 20); do
    S=$(curl -s "$API/$1?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))')
    [ "$S" = "FINISHED" ] && return 0
    [ "$S" = "ERROR" ] && { echo "container ERROR: $1"; exit 1; }
    sleep 3
  done
  echo "container timeout: $1"; exit 1
}
CHILDREN=()
for N in "${NAMES[@]}"; do
  URL="https://raw.githubusercontent.com/bestcjh11/insta-images/$BR/$N"
  for _ in 1 2 3 4 5 6; do curl -sf -o /dev/null "$URL" && break; sleep 3; done
  C=$(curl -s -X POST "$API/$IG_USER/media" --form-string "image_url=$URL" --form-string "is_carousel_item=true" | jid)
  wait_ready "$C"; CHILDREN+=("$C")
done
KIDS=$(IFS=,; echo "${CHILDREN[*]}")
CID=$(curl -s -X POST "$API/$IG_USER/media" --form-string "media_type=CAROUSEL" --form-string "children=$KIDS" --form-string "caption=$(cat "$CAPTION_FILE")" | jid)
wait_ready "$CID"
MID=$(curl -s -X POST "$API/$IG_USER/media_publish" --form-string "creation_id=$CID" | jid)
curl -s "$API/$MID?fields=permalink,timestamp"; echo
