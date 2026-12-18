<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-bid-clarification-petition.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-bid-clarification-petition'
)

$ErrorActionPreference = 'Stop'
$SkillId = '343'
$SkillSlug = 'reb-bid-clarification-petition'
$RepoUrl = 'https://github.com/vbc-official/reb-bid-clarification-petition.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin gói thầu và văn bản liên quan'; Detail = 'Mã TBMT, tên gói thầu, Bên mời thầu, Chủ đầu tư, nội dung E-HSMT hoặc Thông báo kết quả lựa chọn nhà thầu.' },
    @{ Field = 'Nội dung cần làm rõ hoặc kiến nghị'; Detail = 'Điều khoản cụ thể trong E-HSMT bị mâu thuẫn/hạn chế cạnh tranh, hoặc lý do nhà thầu bị loại trong Báo cáo đánh giá.' },
    @{ Field = 'Tài liệu chứng minh kèm theo'; Detail = 'Bản sao E-HSDT đã nộp, tài liệu chứng minh năng lực/kỹ thuật hợp lệ, trích dẫn điều khoản Luật Đấu thầu/Thông tư 06/2024.' },
    @{ Field = 'Thời điểm phát sinh sự kiện'; Detail = 'Ngày đóng thầu hoặc ngày đăng tải kết quả lựa chọn nhà thầu để tính thời hiệu nộp văn bản đúng luật.' }
)
$Checklist = @(
    'Văn bản đề nghị làm rõ E-HSMT (Clarification Request) chuẩn trích dẫn pháp lý.',
    'Văn bản giải trình làm rõ E-HSDT kèm bộ tài liệu chứng minh bổ sung.',
    'Đơn kiến nghị kết quả lựa chọn nhà thầu gửi Chủ đầu tư / Người có thẩm quyền.',
    'Bảng theo dõi thời hiệu (Timeline Tracker) và chứng từ nộp chi phí kiến nghị.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn Văn bản làm rõ E-HSMT và kiến nghị kết quả lựa chọn nhà thầu'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
