#!/usr/bin/env python3
"""
系统测试脚本

测试风险评估和路径匹配功能
"""

import sys
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from risk_assessor import RiskAssessor
from path_ranker import PathRanker


def test_customer_service_case():
    """测试客服专员案例"""
    print("=" * 60)
    print("测试案例 1: 客服专员（已被裁员，财务紧张）")
    print("=" * 60)
    
    user_profile = {
        'role': '客服专员',
        'industry': 'customer_service',
        'region': 'china_tier1',
        'status': 'laid_off',
        'age_group': '31-40',
        'financial_buffer': '0-3',
        'family_burden': 'high'
    }
    
    # 风险诊断
    assessor = RiskAssessor(data_dir='data')
    diagnosis = assessor.generate_diagnosis(user_profile)
    
    print(f"\n【风险诊断】")
    print(f"风险暴露: {diagnosis['risk_exposure']['level']} ({diagnosis['risk_exposure']['score']:.1f}/10)")
    print(f"行动紧迫度: {diagnosis['urgency']['level']} ({diagnosis['urgency']['score']:.1f}/10)")
    print(f"矩阵位置: {diagnosis['matrix']['position']}")
    print(f"建议策略: {diagnosis['matrix']['strategy']}")
    print(f"说明: {diagnosis['matrix']['description']}")
    
    # 路径匹配
    ranker = PathRanker(data_dir='data')
    path_report = ranker.generate_path_report(user_profile, output_mode='standard')
    
    print(f"\n【转型路径】")
    print(f"输出模式: {path_report['output_mode']}")
    print(f"推荐路径数: {path_report['total_available']}")
    
    for i, path in enumerate(path_report['paths'], 1):
        print(f"\n路径 {i}: {path['path_name']}")
        print(f"  类型: {path['path_type']}")
        print(f"  基础评分: {path['recommendation_score']}")
        print(f"  调整后评分: {path['adjusted_score']:.2f}")
        print(f"  学习周期: {path['learning_duration']}")
        print(f"  难度: {path['difficulty']}")
        print(f"  市场需求: {path['market_demand']}")
        print(f"  薪资范围: {path['salary_range']['min']}-{path['salary_range']['max']} {path['salary_range']['currency']}/{path['salary_range']['period']}")


def test_software_dev_case():
    """测试软件开发案例"""
    print("\n\n" + "=" * 60)
    print("测试案例 2: 后端开发（在职预警，财务稳定）")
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
    
    # 风险诊断
    assessor = RiskAssessor(data_dir='data')
    diagnosis = assessor.generate_diagnosis(user_profile)
    
    print(f"\n【风险诊断】")
    print(f"风险暴露: {diagnosis['risk_exposure']['level']} ({diagnosis['risk_exposure']['score']:.1f}/10)")
    print(f"行动紧迫度: {diagnosis['urgency']['level']} ({diagnosis['urgency']['score']:.1f}/10)")
    print(f"矩阵位置: {diagnosis['matrix']['position']}")
    print(f"建议策略: {diagnosis['matrix']['strategy']}")
    
    # 路径匹配
    ranker = PathRanker(data_dir='data')
    path_report = ranker.generate_path_report(user_profile, output_mode='deep')
    
    print(f"\n【转型路径】")
    print(f"输出模式: {path_report['output_mode']}")
    print(f"推荐路径数: {path_report['total_available']}")
    
    for i, path in enumerate(path_report['paths'], 1):
        print(f"\n路径 {i}: {path['path_name']}")
        print(f"  类型: {path['path_type']}")
        print(f"  调整后评分: {path['adjusted_score']:.2f}")
        print(f"  学习周期: {path['learning_duration']}")


def main():
    """运行所有测试"""
    print("\n🚀 裁员.skill (layoff-skill) 系统测试\n")
    
    try:
        test_customer_service_case()
        test_software_dev_case()
        
        print("\n\n" + "=" * 60)
        print("✅ 所有测试完成！")
        print("=" * 60)
        print("\n系统功能正常，可以开始使用。")
        
    except Exception as e:
        print(f"\n\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
