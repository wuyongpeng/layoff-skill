#!/usr/bin/env python3
"""
Risk Assessor - 双轴风险诊断模块

评估用户的风险暴露和行动紧迫度
"""

import csv
from pathlib import Path
from typing import Dict, Tuple

from taxonomy import DEFAULT_CODE, normalize_code, resolve_profile_category


class RiskAssessor:
    """风险评估器"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.industry_impact = self._load_industry_impact()
    
    def _load_industry_impact(self) -> Dict:
        """加载行业影响数据"""
        impact_file = self.data_dir / "industry_impact.csv"
        impact_data = {}
        
        if impact_file.exists():
            with open(impact_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    impact_data[row['industry_code']] = {
                        'ai_impact_score': float(row['ai_impact_score']),
                        'automation_risk': row['automation_risk'],
                        'job_growth_trend': row['job_growth_trend']
                    }
        
        return impact_data
    
    def assess_risk_exposure(self, user_profile: Dict) -> Tuple[str, float, Dict]:
        """
        评估风险暴露
        
        Args:
            user_profile: 用户画像
            
        Returns:
            (风险等级, 风险评分, 详细因素)
        """
        role = user_profile.get('role', '')
        industry = normalize_code(user_profile.get('industry', DEFAULT_CODE))

        if industry not in self.industry_impact:
            role_based_industry = resolve_profile_category(role, industry)
            if role_based_industry in self.industry_impact:
                industry = role_based_industry
        
        # 获取行业基础风险
        industry_data = self.industry_impact.get(industry, {
            'ai_impact_score': 5.0,
            'automation_risk': 'medium',
            'job_growth_trend': 'stable'
        })
        
        base_score = industry_data['ai_impact_score']
        
        # 任务结构分析（简化版，实际应基于更详细的岗位分析）
        task_factors = self._analyze_task_structure(role)
        
        # 综合评分
        final_score = base_score * 0.6 + task_factors['score'] * 0.4
        
        # 确定风险等级
        if final_score >= 7.0:
            risk_level = "high"
        elif final_score >= 4.0:
            risk_level = "medium"
        else:
            risk_level = "low"
        
        factors = {
            'industry_code': industry,
            'industry_impact': industry_data,
            'task_analysis': task_factors,
            'final_score': final_score
        }
        
        return risk_level, final_score, factors

    
    def _analyze_task_structure(self, role: str) -> Dict:
        """
        分析任务结构（简化版）
        
        实际应用中应基于更详细的岗位数据库
        """
        # 简化的关键词匹配
        high_risk_keywords = [
            '客服', '翻译', '数据录入', '文员', '行政', '电销', '出纳',
            '审核', '标注', 'clerk', 'receptionist', 'translator'
        ]
        medium_risk_keywords = [
            '开发', '设计', '运营', '销售', '会计', '财务', '测试', '运维',
            'developer', 'designer', 'operations', 'sales', 'accounting',
            'finance', 'qa', 'devops'
        ]
        
        role_lower = role.lower()
        
        if any(keyword in role_lower for keyword in high_risk_keywords):
            return {'score': 8.0, 'category': 'high_automation'}
        elif any(keyword in role_lower for keyword in medium_risk_keywords):
            return {'score': 5.0, 'category': 'medium_automation'}
        else:
            return {'score': 3.0, 'category': 'low_automation'}
    
    def assess_urgency(self, user_profile: Dict) -> Tuple[str, float, Dict]:
        """
        评估行动紧迫度
        
        Args:
            user_profile: 用户画像
            
        Returns:
            (紧迫度等级, 紧迫度评分, 详细因素)
        """
        status = user_profile.get('status', 'employed_warning')
        financial_buffer = user_profile.get('financial_buffer', '4-12')
        family_burden = user_profile.get('family_burden', 'low')
        
        # 就业状态评分（权重 40%）
        status_scores = {
            'laid_off': 10.0,
            'employed_warning': 6.0,
            'freelance': 5.0,
            'other': 5.0
        }
        status_score = status_scores.get(status, 5.0)
        
        # 财务压力评分（权重 30%）
        financial_scores = {
            '0-3': 10.0,
            '4-12': 5.0,
            '13+': 2.0
        }
        financial_score = financial_scores.get(financial_buffer, 5.0)
        
        # 家庭负担评分（权重 20%）
        burden_scores = {
            'high': 8.0,
            'medium': 5.0,
            'low': 2.0
        }
        burden_score = burden_scores.get(family_burden, 2.0)
        
        # 综合评分
        final_score = (
            status_score * 0.4 +
            financial_score * 0.3 +
            burden_score * 0.2 +
            5.0 * 0.1  # 心理状态默认中等
        )
        
        # 确定紧迫度等级
        if final_score >= 7.0:
            urgency_level = "high"
        elif final_score >= 4.0:
            urgency_level = "medium"
        else:
            urgency_level = "low"
        
        factors = {
            'status_score': status_score,
            'financial_score': financial_score,
            'burden_score': burden_score,
            'final_score': final_score
        }
        
        return urgency_level, final_score, factors
    
    def get_matrix_position(self, risk_level: str, urgency_level: str) -> Dict:
        """
        获取矩阵位置和策略建议
        
        Args:
            risk_level: 风险暴露等级
            urgency_level: 行动紧迫度等级
            
        Returns:
            矩阵位置信息和策略建议
        """
        strategies = {
            ('high', 'high'): {
                'position': '高风险暴露 × 高紧迫度',
                'strategy': '紧急行动',
                'description': '建议立即启动紧急缓冲和快速转行准备'
            },
            ('high', 'medium'): {
                'position': '高风险暴露 × 中紧迫度',
                'strategy': '积极转型',
                'description': '建议在 3-6 个月内完成转型准备'
            },
            ('high', 'low'): {
                'position': '高风险暴露 × 低紧迫度',
                'strategy': '观察准备',
                'description': '建议持续关注行业动态，提前准备转型'
            },
            ('medium', 'high'): {
                'position': '中风险暴露 × 高紧迫度',
                'strategy': '加速准备',
                'description': '建议在稳定当前状况的同时，加速技能提升'
            },
            ('medium', 'medium'): {
                'position': '中风险暴露 × 中紧迫度',
                'strategy': '稳步转型',
                'description': '建议制定 6-12 个月的转型计划'
            },
            ('medium', 'low'): {
                'position': '中风险暴露 × 低紧迫度',
                'strategy': '持续学习',
                'description': '建议保持学习，逐步提升技能'
            },
            ('low', 'high'): {
                'position': '低风险暴露 × 高紧迫度',
                'strategy': '优化方向',
                'description': '建议优化当前职业方向，寻找更好机会'
            },
            ('low', 'medium'): {
                'position': '低风险暴露 × 中紧迫度',
                'strategy': '技能升级',
                'description': '建议在现有领域内升级技能'
            },
            ('low', 'low'): {
                'position': '低风险暴露 × 低紧迫度',
                'strategy': '保持现状',
                'description': '建议保持现状，关注行业发展'
            }
        }
        
        return strategies.get((risk_level, urgency_level), strategies[('medium', 'medium')])
    
    def generate_diagnosis(self, user_profile: Dict) -> Dict:
        """
        生成完整诊断报告
        
        Args:
            user_profile: 用户画像
            
        Returns:
            诊断报告
        """
        # 评估风险暴露
        risk_level, risk_score, risk_factors = self.assess_risk_exposure(user_profile)
        
        # 评估行动紧迫度
        urgency_level, urgency_score, urgency_factors = self.assess_urgency(user_profile)
        
        # 获取矩阵位置
        matrix_info = self.get_matrix_position(risk_level, urgency_level)
        
        return {
            'risk_exposure': {
                'level': risk_level,
                'score': risk_score,
                'factors': risk_factors
            },
            'urgency': {
                'level': urgency_level,
                'score': urgency_score,
                'factors': urgency_factors
            },
            'matrix': matrix_info
        }


def main():
    """测试函数"""
    assessor = RiskAssessor()
    
    # 测试用户画像
    test_profile = {
        'role': '客服专员',
        'industry': 'customer_service',
        'region': 'china_tier1',
        'status': 'laid_off',
        'age_group': '31-40',
        'financial_buffer': '0-3',
        'family_burden': 'high'
    }
    
    diagnosis = assessor.generate_diagnosis(test_profile)
    
    print("=== 风险诊断报告 ===")
    print(f"\n风险暴露: {diagnosis['risk_exposure']['level']} ({diagnosis['risk_exposure']['score']:.1f}/10)")
    print(f"行动紧迫度: {diagnosis['urgency']['level']} ({diagnosis['urgency']['score']:.1f}/10)")
    print(f"\n矩阵位置: {diagnosis['matrix']['position']}")
    print(f"建议策略: {diagnosis['matrix']['strategy']}")
    print(f"说明: {diagnosis['matrix']['description']}")


if __name__ == '__main__':
    main()
