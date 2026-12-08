#!/usr/bin/env bash
# 사용법: scripts/insta_post.sh <이미지.jpg> <캡션.txt>
# 사용자가 게시를 승인한 뒤에만 실행합니다.
# 1) tmp-post 브랜치에 이미지를 올리고  2) 인스타 게시  3) 바로 이미지를 지우는 커밋을 올립니다.
# main 브랜치에는 이미지가 남지 않습니다. (이 환경은 브랜치 삭제/강제 푸시가 막혀 있어
#  git 기록에는 남습니다. 기록까지 지우려면 GitHub에서 tmp-post 브랜치를 삭제하세요.)
set -euo pipefail
IMG="$1"; CAPTION_FILE="$2"
[ -s "$IMG" ] || { echo "이미지 파일 없음: $IMG"; exit 1; }
[ -s "$CAPTION_FILE" ] || { echo "캡션 파일 없음/비어 있음: $CAPTION_FILE (게시 중단)"; exit 1; }
IG_USER="17841457133848153"
API="https://graph.facebook.com/v21.0"
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
BR="tmp-post"
NAME="post.jpg"

export GIT_AUTHOR_NAME=bestcjh11 GIT_AUTHOR_EMAIL=bestcjh11@users.noreply.github.com GIT_COMMITTER_NAME=bestcjh11 GIT_COMMITTER_EMAIL=bestcjh11@users.noreply.github.com
cd "$REPO_DIR"
# 작업 폴더는 건드리지 않고, 사진 한 장만 든 커밋을 tmp-post 브랜치 끝에 이어 붙인다
PARENT=""
if git fetch -q --depth=1 origin "$BR" 2>/dev/null; then PARENT="-p $(git rev-parse FETCH_HEAD)"; fi
BLOB=$(git hash-object -w "$IMG")
TREE=$(printf '100644 blob %s\t%s\n' "$BLOB" "$NAME" | git mktree)
COMMIT=$(git commit-tree "$TREE" $PARENT -m "temp image for instagram post")
git push -q origin "$COMMIT:refs/heads/$BR"

cleanup() {
  EMPTY=$(git mktree </dev/null)
  C2=$(git commit-tree "$EMPTY" -p "$COMMIT" -m "remove temp image")
  git push -q origin "$C2:refs/heads/$BR" && echo "GitHub 사진 삭제 완료 (tmp-post 브랜치에서 제거)" || echo "경고: GitHub 사진 삭제 실패"
}
trap cleanup EXIT

URL="https://raw.githubusercontent.com/bestcjh11/insta-images/$BR/$NAME"
for i in 1 2 3 4 5 6; do curl -sf -o /dev/null "$URL" && break; sleep 3; done

CID=$(curl -s -X POST "$API/$IG_USER/media" --form-string "image_url=$URL" --form-string "caption=$(cat "$CAPTION_FILE")" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or sys.exit("container error: "+json.dumps(d,ensure_ascii=False)))')
for i in $(seq 1 20); do
  S=$(curl -s "$API/$CID?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))')
  [ "$S" = "FINISHED" ] && break
  [ "$S" = "ERROR" ] && { echo "container ERROR"; exit 1; }
  sleep 3
done
MID=$(curl -s -X POST "$API/$IG_USER/media_publish" --form-string "creation_id=$CID" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("id") or sys.exit("publish error: "+json.dumps(d,ensure_ascii=False)))')
curl -s "$API/$MID?fields=permalink,timestamp"; echo
