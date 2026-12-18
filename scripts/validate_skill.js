#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
