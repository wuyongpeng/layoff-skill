# layoff-skill (裁员.skill)

> 裁员应对方案与 AI 时代职业转型策略

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../../LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<div align="center">

**当 AI 重塑职场，当裁员成为现实**  
**我们帮你稳住当下、规划下一步、重建秩序**

[快速开始](#安装) · [核心特性](#核心特性) · [使用方法](#使用方法) · [贡献指南](#贡献指南)

[中文说明](README_ZH.md) | **[English](../../README.md)**

</div>

---

## 项目概述

**裁员.skill** 是一个面向裁员冲击与 AI 职场重构的转型助手 Skill。核心目标：

- 帮助用户**稳住当下**（情绪安抚、现金流止血、本地资源对接）
- 规划**下一步职业路径**（风险诊断、可迁移技能评估、转型方向推荐）
- 逐步**重建职业与生活秩序**（30 天行动计划、社群连接、成功案例库）

## 核心特性

### 🎯 最小必要画像
- 仅 4 项必填信息（岗位、行业、地区、状态）
- 尊重隐私，不强制收集敏感信息
- 性别不作为核心分流条件

### 📊 双轴风险诊断
- **风险暴露**：岗位被 AI 重塑的可能性
- **行动紧迫度**：失业状态、现金流、家庭负担
- 3×3 矩阵精准定位，避免单一评级的粗糙

### 🔌 插件化架构
- **行业插件**：互联网、零售、客服、翻译、行政等
- **地区插件**：中国（一线/新一线/二三线）、美国、德国、新加坡
- **转型路径插件**：邻近升级、技能重组、全新赛道

### 📝 分级输出模式
- **轻量模式**：情绪焦虑时，1 条路径 + 今日 3 件事
- **标准模式**：2 条路径对比 + 30 天行动计划
- **深度模式**：完整分析 + 预算建议 + 职业叙事模板

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录运行）
mkdir -p .claude/skills
git clone https://github.com/yourusername/layoff-skill .claude/skills/layoff-skill

# 或全局安装（所有项目可用）
git clone https://github.com/yourusername/layoff-skill ~/.claude/skills/layoff-skill
```

### Kiro

```bash
mkdir -p ~/.kiro/skills
git clone https://github.com/yourusername/layoff-skill ~/.kiro/skills/layoff-skill
```

### 依赖安装

```bash
pip3 install -r requirements.txt
```

## 使用方法

在 Claude Code 或 Kiro 中输入：

```
/layoff-skill
```

按照提示回答问题，系统将：
1. 确认输出模式（轻量/标准/深度）
2. 采集最小必要画像（≤8 问）
3. 进行双轴风险诊断
4. 匹配转型路径
5. 生成个性化行动计划

## 项目结构

```
layoff-skill/
├── SKILL.md                    # 唯一入口（YAML frontmatter + Markdown）
├── README.md
├── CHANGELOG.md
├── LICENSE
├── requirements.txt
├── scripts/                    # 确定性任务脚本
│   ├── risk_assessor.py       # 双轴风险诊断
│   ├── path_ranker.py         # 转型路径匹配与排序
│   └── test_system.py         # 系统测试脚本
├── templates/                  # 对话/输出模板
│   ├── intake_minimal.md      # 最小必要画像采集
│   ├── action_plan_template.md # 行动计划模板
│   ├── report_light.md        # 轻量模式报告
│   ├── report_standard.md     # 标准模式报告
│   └── report_deep.md         # 深度模式报告
├── references/                 # 长文档（按需加载）
│   ├── plugin_schema.md       # 插件数据格式规范
│   └── disclaimer_full.md     # 完整免责声明
├── docs/                       # 项目文档
│   ├── lang/                  # 多语言文档
│   │   └── README_ZH.md       # 中文说明
│   ├── PROJECT_SUMMARY.md     # 项目总结
│   ├── QUICKSTART.md          # 快速开始指南
│   ├── INDUSTRY_GROUPING_STRATEGY.md  # 行业分组策略
│   ├── INDUSTRY_EXPANSION_STATUS.md   # 行业扩展状态
│   ├── INDUSTRY_EXPANSION_PLAN.md     # 行业扩展计划
│   ├── INDUSTRY_PLUGINS_COMPLETE.md   # 行业插件完成状态
│   ├── GROUPING_REFACTOR_COMPLETE.md  # 分组重构完成报告
│   ├── RENAME_COMPLETE.md     # 重命名完成报告
│   └── VERIFICATION_REPORT.md # 验证报告
└── data/                       # 插件数据
    ├── industry_impact.csv    # 行业 AI 影响度数据
    ├── industry_plugins/      # 行业插件（16 个）
    │   ├── accounting_basic.json
    │   ├── content_media.json
    │   ├── customer_service.json
    │   ├── customer_service_sales.json
    │   ├── data_entry.json
    │   ├── default.json
    │   ├── education_training.json
    │   ├── finance_accounting.json
    │   ├── hr_legal.json
    │   ├── information_technology.json
    │   ├── marketing_operations.json
    │   ├── office_administrative.json
    │   ├── product_design.json
    │   ├── retail_ecommerce.json
    │   ├── tech.json
    │   └── translation.json
    ├── region_plugins/        # 地区插件
    │   ├── default.json
    │   └── china_tier1.json
    └── transition_paths/      # 转型路径插件
        ├── customer_service.json
        ├── customer_service_sales.json
        ├── software_dev.json
        └── translator.json
```

## 设计原则

### 产品稳健性
- **不做什么**：不替代法律/心理咨询、不基于性别做核心分流、不强制收集敏感信息
- **失败降级**：插件缺失时使用默认值，情绪高危时立即输出援助热线
- **边界清晰**：所有建议均为信息参考，用户需独立决策

### 技术架构
- **渐进式加载**：AI 先读 `SKILL.md` 的 `name` + `description`，触发后加载正文
- **插件化收敛**：MVP 仅三个核心插件（行业、地区、转型路径），避免维护爆炸
- **规则模块**：年龄、财务等维度用权重参数实现，不拆成大量 JSON

## 贡献指南

欢迎社区贡献新的插件数据！

### 贡献流程
1. Fork 本仓库
2. 在 `data/` 对应目录下新增或修改文件
3. 参考 `references/plugin_schema.md` 确保格式正确
4. 提交 Pull Request

### 插件类型
- **行业插件**：新增行业的 AI 影响分析和转型建议
- **地区插件**：新增国家/地区的政策资源和本地化信息
- **转型路径插件**：新增岗位的转型路径和学习资源

## 边界声明

- 本 Skill **不替代**法律意见或心理咨询服务
- 本 Skill **不基于性别、年龄等人口属性做歧视性推荐**
- 所有建议均为信息与行动参考，用户需结合自身情况独立决策

## 许可证

MIT License © 裁员.skill Team

## 致谢

本项目参考了 [colleague-skill](https://github.com/titanwings/colleague-skill) 的架构设计，遵循 [AgentSkills](https://agentskills.io) 开放标准。

---

<div align="center">

**裁员.skill** - 当 AI 重塑职场，当裁员成为现实，我们帮你重新出发

同事走了？用 [同事.skill](https://github.com/titanwings/colleague-skill) 留住 TA  
被裁员了？用 **裁员.skill** 重新出发

</div>
