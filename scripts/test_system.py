#!/usr/bin/env python3
"""
系统测试脚本

验证风险评估、分类归一、路径匹配和数据文件完整性。
"""

import json
import sys
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from path_ranker import PathRanker
from report_generator import generate_report
from risk_assessor import RiskAssessor
from taxonomy import normalize_code, resolve_profile_category


DATA_DIR = Path("data")


def require(condition, message):
    """Raise an assertion with a readable failure message."""
    if not condition:
        raise AssertionError(message)


def print_diagnosis(diagnosis):
    print("\n【风险诊断】")
    print(
        f"风险暴露: {diagnosis['risk_exposure']['level']} "
        f"({diagnosis['risk_exposure']['score']:.1f}/10)"
    )
    print(
        f"行动紧迫度: {diagnosis['urgency']['level']} "
        f"({diagnosis['urgency']['score']:.1f}/10)"
    )
    print(f"行业大类: {diagnosis['risk_exposure']['factors']['industry_code']}")
    print(f"矩阵位置: {diagnosis['matrix']['position']}")
    print(f"建议策略: {diagnosis['matrix']['strategy']}")


def print_paths(path_report):
    print("\n【转型路径】")
    print(f"输出模式: {path_report['output_mode']}")
    print(f"岗位大类: {path_report['role_category']}")
    print(f"路径数据源: {path_report['source_path_code']}")
    print(f"推荐路径数: {path_report['total_available']}")

    for i, path in enumerate(path_report['paths'], 1):
        print(f"\n路径 {i}: {path['path_name']}")
        print(f"  类型: {path['path_type']}")
        print(f"  调整后评分: {path['adjusted_score']:.2f}")
        print(f"  学习周期: {path['learning_duration']}")
        print(f"  难度: {path['difficulty']}")
        print(f"  市场需求: {path['market_demand']}")

        salary = path.get('salary_range')
        if salary:
            print(
                "  薪资范围: "
                f"{salary['min']}-{salary['max']} "
                f"{salary['currency']}/{salary['period']}"
            )


def run_case(
    title,
    user_profile,
    output_mode,
    expected_risk,
    expected_urgency,
    expected_role_category,
    expected_source_path_code,
    expected_path_names,
):
    print("=" * 60)
    print(title)
    print("=" * 60)

    assessor = RiskAssessor(data_dir="data")
    diagnosis = assessor.generate_diagnosis(user_profile)
    print_diagnosis(diagnosis)

    ranker = PathRanker(data_dir="data")
    path_report = ranker.generate_path_report(user_profile, output_mode=output_mode)
    print_paths(path_report)

    require(
        diagnosis['risk_exposure']['level'] == expected_risk,
        f"{title}: expected risk {expected_risk}, got {diagnosis['risk_exposure']['level']}",
    )
    require(
        diagnosis['urgency']['level'] == expected_urgency,
        f"{title}: expected urgency {expected_urgency}, got {diagnosis['urgency']['level']}",
    )
    require(
        path_report['role_category'] == expected_role_category,
        f"{title}: expected category {expected_role_category}, got {path_report['role_category']}",
    )
    require(
        path_report['source_path_code'] == expected_source_path_code,
        f"{title}: expected path source {expected_source_path_code}, got {path_report['source_path_code']}",
    )

    actual_path_names = [path['path_name'] for path in path_report['paths']]
    for expected_name in expected_path_names:
        require(
            expected_name in actual_path_names,
            f"{title}: missing path {expected_name}; got {actual_path_names}",
        )

    print("\n断言: 通过")


def test_customer_service_case():
    """测试客服专员案例，并验证旧行业 code 可归一到新大类。"""
    user_profile = {
        'role': '客服专员',
        'industry': 'customer_service',
        'region': 'china_tier1',
        'status': 'laid_off',
        'age_group': '31-40',
        'financial_buffer': '0-3',
        'family_burden': 'high'
    }

    run_case(
        title="测试案例 1: 客服专员（已被裁员，财务紧张）",
        user_profile=user_profile,
        output_mode="standard",
        expected_risk="high",
        expected_urgency="high",
        expected_role_category="customer_service_sales",
        expected_source_path_code="customer_service_sales",
        expected_path_names=["AI 训练师/数据标注师", "客户成功经理"],
    )


def test_software_dev_case():
    """测试软件开发案例，并验证 IT 大类可 fallback 到 software_dev 路径。"""
    user_profile = {
        'role': '后端开发工程师',
        'industry': 'tech',
        'region': 'china_tier1',
        'status': 'employed_warning',
        'age_group': '20-30',
        'financial_buffer': '13+',
        'family_burden': 'low'
    }

    run_case(
        title="测试案例 2: 后端开发（在职预警，财务稳定）",
        user_profile=user_profile,
        output_mode="deep",
        expected_risk="medium",
        expected_urgency="low",
        expected_role_category="information_technology",
        expected_source_path_code="software_dev",
        expected_path_names=["AI 应用开发工程师", "全栈工程师"],
    )


def test_translation_case():
    """测试翻译案例，并验证旧 translation code 与 translator 路径兼容。"""
    user_profile = {
        'role': '英语翻译',
        'industry': 'translation',
        'region': 'china_tier1',
        'status': 'employed_warning',
        'age_group': '31-40',
        'financial_buffer': '4-12',
        'family_burden': 'low'
    }

    run_case(
        title="测试案例 3: 英语翻译（在职预警，中等缓冲）",
        user_profile=user_profile,
        output_mode="standard",
        expected_risk="high",
        expected_urgency="medium",
        expected_role_category="content_media",
        expected_source_path_code="translator",
        expected_path_names=["AI 翻译审校/后编辑", "本地化项目经理"],
    )


def test_taxonomy_aliases():
    """测试常见旧 code 和 intake 文案能归一到新大类。"""
    print("\n" + "=" * 60)
    print("测试分类 alias")
    print("=" * 60)

    cases = {
        "tech": "information_technology",
        "customer_service": "customer_service_sales",
        "translation": "content_media",
        "data_entry": "office_administrative",
        "客户服务/呼叫中心": "customer_service_sales",
    }

    for source, expected in cases.items():
        actual = normalize_code(source)
        print(f"{source} -> {actual}")
        require(actual == expected, f"expected {source} -> {expected}, got {actual}")

    require(
        resolve_profile_category("后端开发工程师", "tech") == "information_technology",
        "role-based category resolution failed for 后端开发工程师",
    )

    print("\n断言: 通过")


def test_data_files_parse():
    """测试所有 JSON 数据文件可解析。"""
    print("\n" + "=" * 60)
    print("测试 JSON 数据可解析")
    print("=" * 60)

    json_files = sorted(DATA_DIR.glob("**/*.json"))
    require(json_files, "no JSON files found under data/")

    for path in json_files:
        json.loads(path.read_text(encoding="utf-8"))
        print(f"OK {path}")

    print("\n断言: 通过")


def test_industry_impact_has_plugins():
    """测试影响评分表里的大类都有对应行业插件。"""
    print("\n" + "=" * 60)
    print("测试行业影响表与插件对齐")
    print("=" * 60)

    impact_codes = set()
    with (DATA_DIR / "industry_impact.csv").open(encoding="utf-8") as f:
        header = f.readline().strip().split(",")
        code_index = header.index("industry_code")
        for line in f:
            if line.strip():
                impact_codes.add(line.split(",", 1)[code_index])

    plugin_codes = {path.stem for path in (DATA_DIR / "industry_plugins").glob("*.json")}
    missing_plugins = sorted(impact_codes - plugin_codes)

    print(f"影响表大类数: {len(impact_codes)}")
    print(f"行业插件数: {len(plugin_codes)}")
    require(not missing_plugins, f"missing industry plugins: {missing_plugins}")

    print("\n断言: 通过")


def test_report_generator_sample():
    """测试端到端报告生成器。"""
    print("\n" + "=" * 60)
    print("测试 Markdown 报告生成")
    print("=" * 60)

    user_profile = {
        'role': '后端开发工程师',
        'industry': 'tech',
        'region': 'china_tier1',
        'status': 'employed_warning',
        'age_group': '20-30',
        'financial_buffer': '13+',
        'family_burden': 'low'
    }

    report = generate_report(user_profile, output_mode="standard", data_dir="data")
    require("# 裁员.skill 转型报告" in report, "report title missing")
    require("归一大类：information_technology" in report, "normalized category missing")
    require("AI 应用开发工程师" in report, "expected software development path missing")
    require("中国一线城市" in report, "local region resource missing")
    require("免责声明" in report, "disclaimer missing")

    print("报告长度:", len(report))
    print("\n断言: 通过")


def main():
    """运行所有测试"""
    print("\n🚀 裁员.skill (layoff-skill) 系统测试\n")

    try:
        test_taxonomy_aliases()
        test_data_files_parse()
        test_industry_impact_has_plugins()
        test_customer_service_case()
        test_software_dev_case()
        test_translation_case()
        test_report_generator_sample()

        print("\n\n" + "=" * 60)
        print("✅ 所有测试通过！")
        print("=" * 60)
        print("\n系统核心分类和路径推荐功能正常。")

    except Exception as e:
        print(f"\n\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
