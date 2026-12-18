#!/usr/bin/env python3
"""Python runner and input validator for reb-bid-clarification-petition."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "343",
  "slug": "reb-bid-clarification-petition",
  "title": "Soạn Văn bản làm rõ E-HSMT và kiến nghị kết quả lựa chọn nhà thầu",
  "description": "Soạn thảo văn bản đề nghị làm rõ E-HSMT, văn bản giải trình/làm rõ E-HSDT khi Bên mời thầu yêu cầu, và Đơn kiến nghị về kết quả lựa chọn nhà thầu đúng trình tự, thời hiệu theo Điều 90-91 Luật Đấu thầu 2023.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin gói thầu và văn bản liên quan",
      "detail": "Mã TBMT, tên gói thầu, Bên mời thầu, Chủ đầu tư, nội dung E-HSMT hoặc Thông báo kết quả lựa chọn nhà thầu."
    },
    {
      "field": "Nội dung cần làm rõ hoặc kiến nghị",
      "detail": "Điều khoản cụ thể trong E-HSMT bị mâu thuẫn/hạn chế cạnh tranh, hoặc lý do nhà thầu bị loại trong Báo cáo đánh giá."
    },
    {
      "field": "Tài liệu chứng minh kèm theo",
      "detail": "Bản sao E-HSDT đã nộp, tài liệu chứng minh năng lực/kỹ thuật hợp lệ, trích dẫn điều khoản Luật Đấu thầu/Thông tư 06/2024."
    },
    {
      "field": "Thời điểm phát sinh sự kiện",
      "detail": "Ngày đóng thầu hoặc ngày đăng tải kết quả lựa chọn nhà thầu để tính thời hiệu nộp văn bản đúng luật."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra thời hiệu (Deadline) nộp văn bản làm rõ hoặc kiến nghị",
      "actions": [
        "Đề nghị làm rõ E-HSMT: phải gửi trên Hệ thống tối thiểu 03 ngày làm việc trước ngày có thời điểm đóng thầu.",
        "Kiến nghị kết quả lựa chọn nhà thầu: phải gửi trong vòng 10 ngày kể từ ngày thông báo kết quả được đăng tải trên Hệ thống (trước khi ký hợp đồng)."
      ]
    },
    {
      "stepTitle": "Xác định đúng chủ thể nhận văn bản và quy trình gửi",
      "actions": [
        "Gửi yêu cầu làm rõ E-HSMT và kiến nghị trước khi có kết quả đến Bên mời thầu/Chủ đầu tư trực tiếp trên Hệ thống mạng đấu thầu quốc gia.",
        "Nếu không đồng ý với giải quyết của Chủ đầu tư, gửi đơn kiến nghị lên Người có thẩm quyền (kèm Hội đồng tư vấn giải quyết kiến nghị) trong vòng 05 ngày làm việc kể từ ngày hết hạn trả lời."
      ]
    },
    {
      "stepTitle": "Soạn thảo lập luận sắc bén, viện dẫn đúng điều khoản pháp luật",
      "actions": [
        "Trình bày khách quan, ngắn gọn: Nêu trích dẫn chính xác mục/trang của E-HSMT hoặc Kết quả đánh giá -> Đối chiếu với quy định tại Luật Đấu thầu 2023 / Nghị định 24/2024 / Thông tư 06/2024 -> Đề xuất kiến nghị cụ thể.",
        "Tuyệt đối tránh ngôn từ cảm tính, quy chụp; tập trung vào bằng chứng tài liệu đã nộp trong E-HSDT."
      ]
    },
    {
      "stepTitle": "Xử lý yêu cầu làm rõ E-HSDT từ Bên mời thầu (nếu là bên bị hỏi)",
      "actions": [
        "Trả lời đúng thời hạn Bên mời thầu ấn định trên Hệ thống.",
        "Nguyên tắc vàng: Làm rõ E-HSDT không được làm thay đổi nội dung cơ bản của E-HSDT đã nộp và không được làm thay đổi giá dự thầu (trừ sửa lỗi/hiệu chỉnh sai lệch theo quy định)."
      ]
    },
    {
      "stepTitle": "Chuẩn bị chi phí giải quyết kiến nghị (nếu kiến nghị lên Người có thẩm quyền)",
      "actions": [
        "Nộp chi phí giải quyết kiến nghị cho bộ phận thường trực Hội đồng tư vấn theo tỷ lệ quy định tại Nghị định 24/2024/NĐ-CP (được hoàn trả nếu kiến nghị được kết luận là đúng).",
        "Theo dõi văn bản trả lời chính thức và quyết định cuối cùng của Người có thẩm quyền."
      ]
    }
  ],
  "rules": [
    "Thời hiệu kiến nghị kết quả lựa chọn nhà thầu: 10 ngày kể từ ngày kết quả được đăng tải trên Hệ thống mạng đấu thầu quốc gia.",
    "Chi phí giải quyết kiến nghị do nhà thầu nộp lên Hội đồng tư vấn: 0,02% giá dự thầu của nhà thầu có kiến nghị (tối thiểu 2.000.000 đồng và tối đa 50.000.000 đồng) theo Nghị định 24/2024/NĐ-CP.",
    "Khi trả lời làm rõ E-HSDT, nhà thầu được phép bổ sung tài liệu chứng minh tư cách hợp lệ, năng lực, kinh nghiệm nhưng không được thay thế nhân sự/thiết bị đã kê khai làm thay đổi bản chất hồ sơ (trừ trường hợp pháp luật cho phép)."
  ],
  "pitfalls": [
    "Gửi đơn kiến nghị bằng bản giấy qua đường bưu điện mà quên gửi qua Hệ thống mạng đấu thầu quốc gia, hoặc gửi quá thời hiệu 10 ngày nên bị từ chối thụ lý.",
    "Khi làm rõ E-HSDT lại tự ý gửi kèm bảng giá sửa đổi làm thay đổi giá dự thầu, dẫn đến bị loại trực tiếp.",
    "Không nộp chi phí giải quyết kiến nghị khi gửi đơn lên Người có thẩm quyền khiến hồ sơ kiến nghị không được xem xét."
  ],
  "checklist": [
    "Văn bản đề nghị làm rõ E-HSMT (Clarification Request) chuẩn trích dẫn pháp lý.",
    "Văn bản giải trình làm rõ E-HSDT kèm bộ tài liệu chứng minh bổ sung.",
    "Đơn kiến nghị kết quả lựa chọn nhà thầu gửi Chủ đầu tư / Người có thẩm quyền.",
    "Bảng theo dõi thời hiệu (Timeline Tracker) và chứng từ nộp chi phí kiến nghị."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
