#!/usr/bin/env python3
"""
Path Ranker - 转型路径匹配与排序模块

根据用户画像和插件数据，匹配并排序转型路径
"""

import json
from pathlib import Path
from typing import Dict, List, Tuple


class PathRanker:
    """转型路径排序器"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
    
    def load_transition_paths(self, role_category: str) -> Dict:
        """
        加载转型路径数据
        
        Args:
            role_category: 岗位大类代码
            
        Returns:
            转型路径数据
        """
        path_file = self.data_dir / "transition_paths" / f"{role_category}.json"
        
        if path_file.exists():
            with open(path_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # 返回默认数据
            return self._get_default_paths()
    
    def _get_default_paths(self) -> Dict:
        """返回默认转型路径"""
        return {
            'role_category': '通用',
            'role_code': 'default',
            'paths': [
                {
                    'path_id': 'default_upskill',
                    'path_name': '技能提升',
                    'path_type': 'adjacent_upgrade',
                    'recommendation_score': 7.0,
                    'learning_duration': '6 months',
                    'difficulty': 'medium',
                    'market_demand': 'medium'
                }
            ]
        }

    
    def calculate_path_score(self, path: Dict, user_profile: Dict) -> float:
        """
        计算路径评分
        
        Args:
            path: 转型路径数据
            user_profile: 用户画像
            
        Returns:
            调整后的评分
        """
        base_score = path.get('recommendation_score', 5.0)
        
        # 获取权重调整参数
        weight_adjustments = path.get('weight_adjustments', {})
        
        # 年龄调整
        age_group = user_profile.get('age_group', '31-40')
        age_key = f"age_{age_group.replace('-', '_')}"
        age_weight = weight_adjustments.get(age_key, 1.0)
        
        # 财务缓冲调整
        financial_buffer = user_profile.get('financial_buffer', '4-12')
        financial_key = f"financial_buffer_{financial_buffer.replace('-', '_').replace('+', '_plus')}"
        financial_weight = weight_adjustments.get(financial_key, 1.0)
        
        # 综合调整
        adjusted_score = base_score * age_weight * financial_weight
        
        # 确保评分在 0-10 范围内
        return min(10.0, max(0.0, adjusted_score))
    
    def rank_paths(self, user_profile: Dict, max_paths: int = 3) -> List[Dict]:
        """
        排序转型路径
        
        Args:
            user_profile: 用户画像
            max_paths: 最多返回路径数
            
        Returns:
            排序后的路径列表
        """
        # 确定岗位大类
        role = user_profile.get('role', '')
        role_category = self._map_role_to_category(role)
        
        # 加载转型路径
        paths_data = self.load_transition_paths(role_category)
        paths = paths_data.get('paths', [])
        
        # 计算每条路径的调整后评分
        scored_paths = []
        for path in paths:
            adjusted_score = self.calculate_path_score(path, user_profile)
            path_with_score = path.copy()
            path_with_score['adjusted_score'] = adjusted_score
            scored_paths.append(path_with_score)
        
        # 按评分排序
        scored_paths.sort(key=lambda x: x['adjusted_score'], reverse=True)
        
        # 返回前 N 条路径
        return scored_paths[:max_paths]
    
    def _map_role_to_category(self, role: str) -> str:
        """
        将岗位映射到岗位大类
        
        Args:
            role: 岗位名称
            
        Returns:
            岗位大类代码
        """
        role_lower = role.lower()
        
        # 办公与行政支持
        if any(kw in role_lower for kw in ['数据录入', '文员', '行政', '档案', '前台', '秘书', '助理', 'clerk', 'administrative', 'receptionist']):
            return 'office_administrative'
        
        # 客户服务与销售
        elif any(kw in role_lower for kw in ['客服', '销售', '呼叫', '电销', 'customer service', 'sales', 'support']):
            return 'customer_service_sales'
        
        # 财务与会计
        elif any(kw in role_lower for kw in ['会计', '出纳', '财务', 'accounting', 'finance', 'bookkeeper']):
            return 'finance_accounting'
        
        # 内容与媒体
        elif any(kw in role_lower for kw in ['翻译', '编辑', '审核', '标注', '图像', '视频', 'translator', 'editor', 'content']):
            return 'content_media'
        
        # 信息技术
        elif any(kw in role_lower for kw in ['开发', '工程师', '测试', '运维', 'developer', 'engineer', 'qa', 'devops']):
            return 'information_technology'
        
        # 市场营销与运营
        elif any(kw in role_lower for kw in ['营销', '运营', '推广', 'marketing', 'operations', 'seo', 'sem']):
            return 'marketing_operations'
        
        # 人力资源与法律
        elif any(kw in role_lower for kw in ['人力', '招聘', '人事', '法律', 'hr', 'legal', 'recruitment']):
            return 'hr_legal'
        
        # 教育与培训
        elif any(kw in role_lower for kw in ['教师', '培训', '教育', 'teacher', 'trainer', 'education']):
            return 'education_training'
        
        # 零售与电商
        elif any(kw in role_lower for kw in ['零售', '电商', '店员', '收银', 'retail', 'ecommerce', 'cashier']):
            return 'retail_ecommerce'
        
        # 产品与设计
        elif any(kw in role_lower for kw in ['产品', '设计', 'product', 'design', 'ui', 'ux']):
            return 'product_design'
        
        else:
            return 'default'
    
    def generate_path_report(self, user_profile: Dict, output_mode: str = 'standard') -> Dict:
        """
        生成转型路径报告
        
        Args:
            user_profile: 用户画像
            output_mode: 输出模式（light/standard/deep）
            
        Returns:
            路径报告
        """
        # 根据输出模式确定路径数量
        max_paths = {
            'light': 1,
            'standard': 2,
            'deep': 3
        }.get(output_mode, 2)
        
        # 获取排序后的路径
        ranked_paths = self.rank_paths(user_profile, max_paths)
        
        return {
            'output_mode': output_mode,
            'paths': ranked_paths,
            'total_available': len(ranked_paths)
        }


def main():
    """测试函数"""
    ranker = PathRanker()
    
    # 测试用户画像
    test_profile = {
        'role': '客服专员',
        'industry': 'customer_service',
        'region': 'china_tier1',
        'status': 'laid_off',
        'age_group': '31-40',
        'financial_buffer': '4-12'
    }
    
    report = ranker.generate_path_report(test_profile, output_mode='standard')
    
    print("=== 转型路径报告 ===")
    print(f"\n输出模式: {report['output_mode']}")
    print(f"推荐路径数: {report['total_available']}")
    
    for i, path in enumerate(report['paths'], 1):
        print(f"\n路径 {i}: {path['path_name']}")
        print(f"  类型: {path['path_type']}")
        print(f"  基础评分: {path['recommendation_score']}")
        print(f"  调整后评分: {path['adjusted_score']:.2f}")
        print(f"  学习周期: {path['learning_duration']}")
        print(f"  难度: {path['difficulty']}")


if __name__ == '__main__':
    main()
