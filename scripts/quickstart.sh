#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="343"
SKILL_SLUG="reb-bid-clarification-petition"
REPO_URL="https://github.com/vbc-official/reb-bid-clarification-petition.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin gói thầu và văn bản liên quan" "Mã TBMT, tên gói thầu, Bên mời thầu, Chủ đầu tư, nội dung E-HSMT hoặc Thông báo kết quả lựa chọn nhà thầu."
  printf '  - %s: %s\n' "Nội dung cần làm rõ hoặc kiến nghị" "Điều khoản cụ thể trong E-HSMT bị mâu thuẫn/hạn chế cạnh tranh, hoặc lý do nhà thầu bị loại trong Báo cáo đánh giá."
  printf '  - %s: %s\n' "Tài liệu chứng minh kèm theo" "Bản sao E-HSDT đã nộp, tài liệu chứng minh năng lực/kỹ thuật hợp lệ, trích dẫn điều khoản Luật Đấu thầu/Thông tư 06/2024."
  printf '  - %s: %s\n' "Thời điểm phát sinh sự kiện" "Ngày đóng thầu hoặc ngày đăng tải kết quả lựa chọn nhà thầu để tính thời hiệu nộp văn bản đúng luật."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Văn bản đề nghị làm rõ E-HSMT (Clarification Request) chuẩn trích dẫn pháp lý."
  printf '%s\n' "2. [ ] Văn bản giải trình làm rõ E-HSDT kèm bộ tài liệu chứng minh bổ sung."
  printf '%s\n' "3. [ ] Đơn kiến nghị kết quả lựa chọn nhà thầu gửi Chủ đầu tư / Người có thẩm quyền."
  printf '%s\n' "4. [ ] Bảng theo dõi thời hiệu (Timeline Tracker) và chứng từ nộp chi phí kiến nghị."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
