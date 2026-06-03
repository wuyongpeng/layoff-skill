#!/usr/bin/env python3
"""
End-to-end Markdown report generator.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List

from path_ranker import PathRanker
from risk_assessor import RiskAssessor


LEVEL_LABELS = {
    "high": "高",
    "medium": "中",
    "low": "低",
}

PATH_TYPE_LABELS = {
    "adjacent_upgrade": "邻近升级",
    "skill_recombination": "技能重组",
    "new_track": "全新赛道",
}

SAMPLE_PROFILE = {
    "role": "后端开发工程师",
    "industry": "tech",
    "region": "china_tier1",
    "status": "employed_warning",
    "age_group": "20-30",
    "financial_buffer": "13+",
    "family_burden": "low",
}


def _take(items: Iterable, limit: int) -> List:
    return list(items or [])[:limit]


def _load_region_data(data_dir: Path, region_code: str) -> Dict:
    region_dir = data_dir / "region_plugins"
    region_file = region_dir / f"{region_code or 'default'}.json"

    if not region_file.exists():
        region_file = region_dir / "default.json"

    return json.loads(region_file.read_text(encoding="utf-8"))


def _format_contact(contact: Dict) -> str:
    if not contact:
        return "请查询当地官方渠道"

    parts = []
    if contact.get("phone"):
        parts.append(f"电话：{contact['phone']}")
    if contact.get("website"):
        parts.append(f"网站：{contact['website']}")
    if contact.get("address"):
        parts.append(f"地址：{contact['address']}")

    return "；".join(parts) if parts else "请查询当地官方渠道"


def _format_level(level: str) -> str:
    return LEVEL_LABELS.get(level, level)


def _format_path_type(path_type: str) -> str:
    return PATH_TYPE_LABELS.get(path_type, path_type)


def _render_path(path: Dict, index: int) -> List[str]:
    lines = [
        f"### 路径 {index}: {path['path_name']}",
        "",
        f"- 路径类型：{_format_path_type(path.get('path_type', ''))}",
        f"- 推荐评分：{path.get('adjusted_score', path.get('recommendation_score', 0)):.1f}/10",
        f"- 预期周期：{path.get('learning_duration', '待评估')}",
        f"- 难度：{path.get('difficulty', 'medium')}",
        f"- 市场需求：{path.get('market_demand', 'medium')}",
    ]

    salary = path.get("salary_range")
    if salary:
        lines.append(
            "- 薪资范围："
            f"{salary.get('min')}-{salary.get('max')} "
            f"{salary.get('currency')}/{salary.get('period')}"
        )

    if path.get("description"):
        lines.extend(["", path["description"]])

    transferable_skills = _take(path.get("transferable_skills"), 3)
    if transferable_skills:
        lines.extend(["", "**可迁移技能**"])
        for skill in transferable_skills:
            lines.append(
                f"- {skill.get('skill')}: {skill.get('how_to_transfer', '可迁移到新岗位')}"
            )

    skill_gaps = _take(path.get("skill_gaps"), 3)
    if skill_gaps:
        lines.extend(["", "**优先补齐技能**"])
        for gap in skill_gaps:
            lines.append(
                f"- {gap.get('skill')}: {gap.get('estimated_time', '待评估')}，"
                f"难度 {gap.get('learning_difficulty', 'medium')}"
            )

    phases = _take(path.get("learning_path", {}).get("phases"), 3)
    if phases:
        lines.extend(["", "**学习节奏**"])
        for phase in phases:
            lines.append(
                f"- {phase.get('phase_name')}: {phase.get('duration', '待评估')}，"
                f"目标：{'、'.join(_take(phase.get('goals'), 3))}"
            )

    income_sources = _take(path.get("transition_income_sources"), 2)
    if income_sources:
        lines.extend(["", "**过渡期收入**"])
        for income in income_sources:
            lines.append(
                f"- {income.get('description')}: {income.get('expected_income', '收入待评估')}，"
                f"{income.get('time_commitment', '时间投入待评估')}"
            )

    strategies = _take(path.get("job_search_strategy"), 4)
    if strategies:
        lines.extend(["", "**求职策略**"])
        for strategy in strategies:
            lines.append(f"- {strategy}")

    return lines


def _render_local_resources(region_data: Dict) -> List[str]:
    lines = [
        "## 本地资源",
        "",
        f"地区：{region_data.get('region_name', '默认地区')}",
    ]

    policies = _take(region_data.get("policies"), 2)
    if policies:
        lines.extend(["", "### 失业保险/劳动权益"])
        for policy in policies:
            lines.append(f"- **{policy.get('name')}**：{policy.get('description', '')}")
            if policy.get("eligibility"):
                lines.append(f"  - 申请条件：{policy['eligibility']}")
            if policy.get("amount"):
                lines.append(f"  - 金额/待遇：{policy['amount']}")
            lines.append(f"  - 联系方式：{_format_contact(policy.get('contact', {}))}")

    subsidies = _take(region_data.get("training_subsidies"), 1)
    if subsidies:
        lines.extend(["", "### 培训补贴"])
        for subsidy in subsidies:
            lines.append(f"- **{subsidy.get('name')}**：{subsidy.get('amount', '金额因地区而异')}")
            if subsidy.get("eligibility"):
                lines.append(f"  - 申请条件：{subsidy['eligibility']}")
            lines.append(f"  - 联系方式：{_format_contact(subsidy.get('contact', {}))}")

    mental_health = _take(region_data.get("mental_health_resources"), 2)
    if mental_health:
        lines.extend(["", "### 心理支持"])
        for resource in mental_health:
            lines.append(
                f"- **{resource.get('name')}**：{resource.get('phone', '请查询当地热线')}，"
                f"{resource.get('hours', '服务时间请核实')}"
            )

    if region_data.get("notes"):
        lines.extend(["", f"备注：{region_data['notes']}"])

    return lines


def _render_action_plan(output_mode: str) -> List[str]:
    if output_mode == "light":
        return [
            "## 今日最小动作",
            "",
            "1. 5 分钟内：喝水、深呼吸，确认今天只处理最小必要任务。",
            "2. 1 小时内：更新简历最近一段经历，先不用追求完美。",
            "3. 睡前：列出明天要联系的 3 个人或 3 个岗位。",
        ]

    if output_mode == "deep":
        return [
            "## 90 天行动节奏",
            "",
            "1. Day 1-30：稳住现金流，完成目标岗位调研，启动核心技能学习。",
            "2. Day 31-60：完成 2-3 个可展示项目，建立作品集和行业联系人列表。",
            "3. Day 61-90：集中投递、模拟面试、复盘反馈，并准备 offer 选择和入职过渡。",
        ]

    return [
        "## 30 天行动节奏",
        "",
        "1. 第一周：整理财务、申请可用保障、更新简历，收集 10 个目标岗位 JD。",
        "2. 第二周：选择 1 条主路径，完成第一个可展示练习或小项目。",
        "3. 第三周：联系目标行业从业者，做 3 次信息面试，校准求职策略。",
        "4. 第四周：按目标岗位改简历，每天稳定投递并复盘反馈。",
    ]


def generate_report(user_profile: Dict, output_mode: str = "standard", data_dir: str = "data") -> str:
    """Generate a Markdown transition report from a user profile."""
    data_path = Path(data_dir)
    output_mode = output_mode if output_mode in {"light", "standard", "deep"} else "standard"

    diagnosis = RiskAssessor(data_dir=data_dir).generate_diagnosis(user_profile)
    path_report = PathRanker(data_dir=data_dir).generate_path_report(user_profile, output_mode)
    region_data = _load_region_data(data_path, user_profile.get("region", "default"))

    risk = diagnosis["risk_exposure"]
    urgency = diagnosis["urgency"]
    matrix = diagnosis["matrix"]

    lines = [
        "# 裁员.skill 转型报告",
        "",
        f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"报告模式：{output_mode}",
        "",
        "## 画像摘要",
        "",
        f"- 当前岗位：{user_profile.get('role', '未提供')}",
        f"- 行业输入：{user_profile.get('industry', '未提供')}",
        f"- 归一大类：{path_report['role_category']}",
        f"- 地区：{user_profile.get('region', 'default')}",
        f"- 当前状态：{user_profile.get('status', 'employed_warning')}",
        "",
        "## 双轴风险诊断",
        "",
        f"- 风险暴露：{_format_level(risk['level'])}（{risk['score']:.1f}/10）",
        f"- 行动紧迫度：{_format_level(urgency['level'])}（{urgency['score']:.1f}/10）",
        f"- 矩阵位置：{matrix['position']}",
        f"- 建议策略：{matrix['strategy']}。{matrix['description']}",
        "",
        "## 推荐转型路径",
        "",
        f"路径数据源：{path_report['source_path_code']}",
    ]

    for index, path in enumerate(path_report["paths"], 1):
        lines.extend([""])
        lines.extend(_render_path(path, index))

    lines.extend([""])
    lines.extend(_render_action_plan(output_mode))
    lines.extend([""])
    lines.extend(_render_local_resources(region_data))
    lines.extend([
        "",
        "## 心理支持卡",
        "",
        "裁员和 AI 冲击不是个人失败。先稳住现金流和节奏，再逐步恢复选择权。",
        "",
        "## 免责声明",
        "",
        "本报告仅供信息参考，不构成法律意见、心理咨询或财务建议。政策和资源请以当地官方最新信息为准。",
    ])

    return "\n".join(lines).rstrip() + "\n"


def _parse_args():
    parser = argparse.ArgumentParser(description="Generate a layoff-skill Markdown report.")
    parser.add_argument("profile", nargs="?", help="Path to a JSON user profile.")
    parser.add_argument("--mode", choices=["light", "standard", "deep"], default="standard")
    parser.add_argument("--sample", action="store_true", help="Use the built-in sample profile.")
    parser.add_argument("--data-dir", default="data")
    return parser.parse_args()


def main():
    args = _parse_args()

    if args.sample:
        profile = SAMPLE_PROFILE
    elif args.profile:
        profile = json.loads(Path(args.profile).read_text(encoding="utf-8"))
    else:
        raise SystemExit("请提供画像 JSON 文件，或使用 --sample。")

    print(generate_report(profile, output_mode=args.mode, data_dir=args.data_dir))


if __name__ == "__main__":
    main()
