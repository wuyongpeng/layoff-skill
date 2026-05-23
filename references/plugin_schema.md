# 插件数据格式规范

本文档定义了 AI Transition Compass 的三类插件数据格式。

---

## 1. 行业插件（Industry Plugins）

**文件位置**：`data/industry_plugins/{行业}.json`

**文件命名规范**：
- 使用英文小写 + 下划线
- 例如：`tech.json`、`customer_service.json`

### 数据结构

```json
{
  "industry_name": "互联网/科技",
  "industry_code": "tech",
  "ai_impact": {
    "overall_risk": "high",
    "risk_score": 7.5,
    "trend": "accelerating",
    "time_window": "1-3 years"
  },
  "affected_roles": [
    {
      "role": "前端开发",
      "risk_level": "medium",
      "automation_percentage": 40,
      "key_factors": [
        "UI 生成工具快速发展",
        "但复杂交互和性能优化仍需人工",
        "向全栈和架构方向演进"
      ]
    }
  ],
  "transition_opportunities": [
    {
      "direction": "AI 应用开发",
      "demand": "high",
      "learning_curve": "medium",
      "description": "将现有开发技能与 AI 能力结合"
    }
  ],
  "industry_resources": [
    {
      "name": "行业报告",
      "url": "https://example.com",
      "type": "report"
    }
  ]
}
```


### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `industry_name` | string | 是 | 行业中文名称 |
| `industry_code` | string | 是 | 行业代码（与文件名一致） |
| `ai_impact.overall_risk` | string | 是 | 整体风险等级：high/medium/low |
| `ai_impact.risk_score` | number | 是 | 风险评分：0-10 |
| `ai_impact.trend` | string | 是 | 趋势：accelerating/stable/slowing |
| `ai_impact.time_window` | string | 是 | 影响时间窗口 |
| `affected_roles` | array | 是 | 受影响岗位列表 |
| `transition_opportunities` | array | 是 | 转型机会列表 |
| `industry_resources` | array | 否 | 行业资源链接 |

---

## 2. 地区插件（Region Plugins）

**文件位置**：`data/region_plugins/{国家}_{城市等级}.json`

**文件命名规范**：
- 格式：`{国家代码}_{城市等级}.json`
- 例如：`china_tier1.json`、`us_national.json`

### 数据结构

```json
{
  "region_name": "中国一线城市",
  "region_code": "china_tier1",
  "country": "中国",
  "city_tier": "一线",
  "cities": ["北京", "上海", "广州", "深圳"],
  "policies": [
    {
      "name": "失业保险",
      "type": "unemployment_insurance",
      "description": "失业保险金申领",
      "eligibility": "缴纳失业保险满1年，非本人意愿中断就业",
      "amount": "当地最低工资标准的80%-90%",
      "duration": "最长24个月",
      "application_process": [
        "携带身份证、解除劳动合同证明到社保局",
        "填写失业保险金申领表",
        "等待审核（7-15个工作日）"
      ],
      "contact": {
        "phone": "12333",
        "website": "https://example.com",
        "address": "各区社保局"
      }
    }
  ]
}
```


  "training_subsidies": [
    {
      "name": "职业技能培训补贴",
      "amount": "1000-5000元",
      "eligibility": "失业人员、在职低收入人员",
      "application_process": ["参加指定培训机构课程", "考取证书后申请补贴"],
      "contact": {
        "phone": "12333",
        "website": "https://example.com"
      }
    }
  ],
  "employment_services": [
    {
      "name": "公共就业服务中心",
      "services": ["职业指导", "招聘信息", "技能培训"],
      "contact": {
        "phone": "12333",
        "website": "https://example.com",
        "address": "各区就业服务中心"
      }
    }
  ],
  "mental_health_resources": [
    {
      "name": "心理援助热线",
      "phone": "400-161-9995",
      "hours": "24小时",
      "services": ["情绪支持", "危机干预"]
    }
  ],
  "legal_aid": [
    {
      "name": "法律援助中心",
      "services": ["劳动纠纷咨询", "仲裁支持"],
      "contact": {
        "phone": "12348",
        "website": "https://example.com"
      }
    }
  ],
  "cost_of_living": {
    "rent": "3000-8000元/月",
    "food": "1500-3000元/月",
    "transportation": "200-500元/月",
    "total_monthly": "5000-12000元/月"
  },
  "job_market": {
    "competitiveness": "high",
    "average_salary": "8000-20000元/月",
    "key_industries": ["互联网", "金融", "咨询"]
  }
}
```

### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `region_name` | string | 是 | 地区中文名称 |
| `region_code` | string | 是 | 地区代码（与文件名一致） |
| `country` | string | 是 | 国家 |
| `city_tier` | string | 否 | 城市等级（仅中国需要） |
| `cities` | array | 否 | 包含的城市列表 |
| `policies` | array | 是 | 政策列表 |
| `training_subsidies` | array | 否 | 培训补贴列表 |
| `employment_services` | array | 是 | 就业服务列表 |
| `mental_health_resources` | array | 是 | 心理健康资源 |
| `legal_aid` | array | 否 | 法律援助资源 |
| `cost_of_living` | object | 否 | 生活成本 |
| `job_market` | object | 否 | 就业市场信息 |


---

## 3. 转型路径插件（Transition Paths）

**文件位置**：`data/transition_paths/{岗位大类}.json`

**文件命名规范**：
- 使用英文小写 + 下划线
- 例如：`software_dev.json`、`customer_service.json`

### 数据结构

```json
{
  "role_category": "软件开发",
  "role_code": "software_dev",
  "common_titles": ["软件工程师", "后端开发", "全栈开发"],
  "paths": [
    {
      "path_id": "sd_to_ai_dev",
      "path_name": "AI 应用开发工程师",
      "path_type": "skill_recombination",
      "recommendation_score": 9.0,
      "learning_duration": "6 months",
      "difficulty": "medium",
      "market_demand": "high",
      "salary_range": {
        "min": 15000,
        "max": 40000,
        "currency": "CNY",
        "period": "monthly"
      },
      "transferable_skills": [
        {
          "skill": "编程能力",
          "match_percentage": 90,
          "how_to_transfer": "直接应用于 AI 模型集成和应用开发"
        },
        {
          "skill": "系统设计",
          "match_percentage": 80,
          "how_to_transfer": "用于设计 AI 应用架构"
        }
      ],
      "skill_gaps": [
        {
          "skill": "机器学习基础",
          "importance": "high",
          "learning_difficulty": "medium",
          "estimated_time": "2 months",
          "learning_methods": ["在线课程", "实战项目"]
        }
      ]
    }
  ]
}
```


      "learning_path": {
        "phases": [
          {
            "phase_number": 1,
            "phase_name": "基础建设",
            "duration": "2 months",
            "goals": ["掌握 Python 编程", "理解机器学习基本概念"],
            "content": [
              {
                "topic": "Python 编程",
                "resources": [
                  {
                    "name": "Python for Data Science",
                    "type": "course",
                    "url": "https://example.com",
                    "price": 0,
                    "duration": "40 hours"
                  }
                ]
              }
            ],
            "milestones": [
              "完成 5 个 Python 练习项目",
              "理解监督学习和非监督学习的区别"
            ]
          }
        ]
      },
      "transition_income_sources": [
        {
          "type": "stepping_stone_job",
          "description": "数据标注/测试工程师",
          "expected_income": "5000-8000元/月",
          "time_commitment": "兼职或全职"
        }
      ],
      "job_search_strategy": [
        "突出编程能力和快速学习能力",
        "建立 GitHub 作品集，展示 AI 项目",
        "关注 AI 创业公司和大厂 AI 部门",
        "参加 AI 黑客松和竞赛"
      ],
      "success_cases": [
        {
          "background": "5年后端开发经验",
          "transition_path": "自学机器学习 + 参加 Kaggle 竞赛",
          "timeline": "6个月",
          "outcome": "加入 AI 创业公司，薪资涨幅 30%"
        }
      ],
      "risks": [
        {
          "risk": "AI 领域竞争激烈",
          "probability": "high",
          "impact": "medium",
          "mitigation": "专注于特定垂直领域（如医疗 AI、金融 AI）"
        }
      ],
      "weight_adjustments": {
        "age_20_30": 1.2,
        "age_31_40": 1.0,
        "age_41_50": 0.7,
        "age_50_plus": 0.4,
        "financial_buffer_0_3": 0.8,
        "financial_buffer_4_12": 1.0,
        "financial_buffer_13_plus": 1.2
      }
    }
  ]
}
```


### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `role_category` | string | 是 | 岗位大类中文名称 |
| `role_code` | string | 是 | 岗位代码（与文件名一致） |
| `common_titles` | array | 是 | 常见岗位名称 |
| `paths` | array | 是 | 转型路径列表 |
| `paths[].path_id` | string | 是 | 路径唯一标识 |
| `paths[].path_name` | string | 是 | 路径名称 |
| `paths[].path_type` | string | 是 | 路径类型：adjacent_upgrade/skill_recombination/new_track |
| `paths[].recommendation_score` | number | 是 | 推荐评分：0-10 |
| `paths[].learning_duration` | string | 是 | 学习周期 |
| `paths[].difficulty` | string | 是 | 难度：high/medium/low |
| `paths[].market_demand` | string | 是 | 市场需求：high/medium/low |
| `paths[].salary_range` | object | 是 | 薪资范围 |
| `paths[].transferable_skills` | array | 是 | 可迁移技能列表 |
| `paths[].skill_gaps` | array | 是 | 技能差距列表 |
| `paths[].learning_path` | object | 是 | 学习路径 |
| `paths[].transition_income_sources` | array | 否 | 过渡期收入来源 |
| `paths[].job_search_strategy` | array | 是 | 求职策略 |
| `paths[].success_cases` | array | 否 | 成功案例 |
| `paths[].risks` | array | 否 | 风险列表 |
| `paths[].weight_adjustments` | object | 是 | 权重调整参数 |

### 路径类型说明

- **adjacent_upgrade**（邻近升级）：在现有领域内升级，例如：前端开发 → 全栈开发
- **skill_recombination**（技能重组）：将现有技能与新技能结合，例如：软件开发 → AI 应用开发
- **new_track**（全新赛道）：完全转换到新领域，例如：翻译 → 产品经理

### 权重调整参数说明

权重调整参数用于根据用户的年龄和财务缓冲调整路径推荐优先级：

- **年龄权重**：
  - `age_20_30`: 1.2（年轻群体，学习能力强）
  - `age_31_40`: 1.0（基准）
  - `age_41_50`: 0.7（需考虑雇主偏见）
  - `age_50_plus`: 0.4（转型难度较大）

- **财务缓冲权重**：
  - `financial_buffer_0_3`: 0.8（需优先考虑快速就业）
  - `financial_buffer_4_12`: 1.0（基准）
  - `financial_buffer_13_plus`: 1.2（可以承受更长学习周期）

---

## 4. 行业影响数据（Industry Impact CSV）

**文件位置**：`data/industry_impact.csv`

### 数据结构

```csv
industry_code,industry_name,ai_impact_score,automation_risk,job_growth_trend,notes
tech,互联网/科技,7.5,high,stable,部分岗位被AI替代但新岗位也在增加
retail,零售/电商,8.0,high,declining,自动化和AI客服快速普及
customer_service,客户服务,9.0,very_high,declining,AI客服已大规模应用
translation,翻译/本地化,8.5,high,declining,机器翻译快速发展
administrative,行政/文秘,7.0,medium,declining,重复性任务被自动化
finance,金融/保险,6.5,medium,stable,部分岗位被AI替代但监管和决策仍需人工
education,教育/培训,5.0,low,growing,AI辅助但难以完全替代
manufacturing,制造业,7.5,high,stable,自动化程度高但需要人工监督
healthcare,医疗健康,4.0,low,growing,AI辅助诊断但医生角色不可替代
```

### 字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| `industry_code` | string | 行业代码（与插件文件名一致） |
| `industry_name` | string | 行业中文名称 |
| `ai_impact_score` | number | AI 影响评分：0-10 |
| `automation_risk` | string | 自动化风险：very_high/high/medium/low |
| `job_growth_trend` | string | 就业增长趋势：growing/stable/declining |
| `notes` | string | 备注说明 |

---

## 贡献指南

### 新增插件

1. 参考对应的数据结构创建 JSON 文件
2. 确保所有必填字段都已填写
3. 在 `data/` 对应目录下保存文件
4. 提交 Pull Request

### 更新现有插件

1. 保持数据结构不变
2. 更新具体字段内容
3. 在 PR 中说明更新理由和数据来源

### 数据质量要求

- **准确性**：数据应基于可靠来源（官方报告、行业研究等）
- **时效性**：定期更新（建议每季度检查一次）
- **本地化**：地区插件应包含具体的本地化信息（电话、地址、网站）
- **可操作性**：提供具体的行动建议，而非泛泛而谈

---

## 版本历史

- **v0.1.0**（2026-05-23）：初始版本，定义三类插件格式
