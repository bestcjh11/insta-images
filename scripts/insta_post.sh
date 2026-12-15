#!/usr/bin/env bash
# 사용법: [IG_USER=<계정ID>] scripts/insta_post.sh <캡션.txt> <이미지1.jpg> [이미지2.jpg ...]   (2장 이상이면 캐러셀)
# 사용자가 게시를 승인한 뒤에만 실행합니다.
# 1) tmp-post 브랜치에 이미지를 올리고  2) 인스타 게시  3) 바로 이미지를 지우는 커밋을 올립니다.
# main 브랜치에는 이미지가 남지 않습니다. (이 환경은 브랜치 삭제/강제 푸시가 막혀 있어
#  git 기록에는 남습니다. 기록까지 지우려면 GitHub에서 tmp-post 브랜치를 삭제하세요.)
set -euo pipefail
CAPTION_FILE="$1"; shift
[ -s "$CAPTION_FILE" ] || { echo "캡션 파일 없음/비어 있음: $CAPTION_FILE (게시 중단)"; exit 1; }
[ $# -ge 1 ] && [ $# -le 10 ] || { echo "이미지는 1~10장"; exit 1; }
for f in "$@"; do [ -s "$f" ] || { echo "이미지 파일 없음: $f"; exit 1; }; done
IG_USER="${IG_USER:-17841457133848153}";  # 자전거 계정: IG_USER=17841461959973519
 API="https://graph.facebook.com/v21.0"
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"; BR="tmp-post"
export GIT_AUTHOR_NAME=bestcjh11 GIT_AUTHOR_EMAIL=bestcjh11@users.noreply.github.com GIT_COMMITTER_NAME=bestcjh11 GIT_COMMITTER_EMAIL=bestcjh11@users.noreply.github.com
cd "$REPO_DIR"
jid() { python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or sys.exit("API error: "+json.dumps(d,ensure_ascii=False)))'; }
wait_ready() { for i in $(seq 1 30); do
  S=$(curl -s "$API/$1?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))')
  [ "$S" = "FINISHED" ] && return 0; [ "$S" = "ERROR" ] && { echo "container ERROR $1"; exit 1; }; sleep 3; done; echo "timeout $1"; exit 1; }

# 작업 폴더는 건드리지 않고, 사진만 든 커밋을 tmp-post 브랜치 끝에 이어 붙인다
PARENT=""; if git fetch -q --depth=1 origin "$BR" 2>/dev/null; then PARENT="-p $(git rev-parse FETCH_HEAD)"; fi
TREE_IN=""; n=0
for f in "$@"; do n=$((n+1)); TREE_IN+="100644 blob $(git hash-object -w "$f")	post$n.jpg"$'\n'; done
TREE=$(printf '%s' "$TREE_IN" | git mktree)
COMMIT=$(git commit-tree "$TREE" $PARENT -m "temp images for instagram post")
git push -q origin "$COMMIT:refs/heads/$BR"
cleanup() {
  C2=$(git commit-tree "$(git mktree </dev/null)" -p "$COMMIT" -m "remove temp images")
  git push -q origin "$C2:refs/heads/$BR" && echo "GitHub 사진 삭제 완료 (tmp-post 브랜치에서 제거)" || echo "경고: GitHub 사진 삭제 실패"
}
trap cleanup EXIT
BASE="https://raw.githubusercontent.com/bestcjh11/insta-images/$COMMIT"
for k in $(seq 1 $n); do for i in 1 2 3 4 5 6; do curl -sf -o /dev/null "$BASE/post$k.jpg" && break; sleep 3; done; done
CAPTION="$(cat "$CAPTION_FILE")"
if [ "$n" -eq 1 ]; then
  CID=$(curl -s -X POST "$API/$IG_USER/media" --form-string "image_url=$BASE/post1.jpg" --form-string "caption=$CAPTION" | jid)
else
  KIDS=""
  for k in $(seq 1 $n); do
    K=$(curl -s -X POST "$API/$IG_USER/media" --form-string "image_url=$BASE/post$k.jpg" --form-string "is_carousel_item=true" | jid)
    wait_ready "$K"; KIDS="${KIDS:+$KIDS,}$K"
  done
  CID=$(curl -s -X POST "$API/$IG_USER/media" --form-string "media_type=CAROUSEL" --form-string "children=$KIDS" --form-string "caption=$CAPTION" | jid)
fi
wait_ready "$CID"
MID=$(curl -s -X POST "$API/$IG_USER/media_publish" --form-string "creation_id=$CID" | jid)
curl -s "$API/$MID?fields=permalink,timestamp,caption"; echo
