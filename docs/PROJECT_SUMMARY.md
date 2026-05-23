# AI Transition Compass - 项目构建总结

## 项目概述

**裁员.skill (layoff-skill)** 是一个面向 AI 浪潮的裁员应对与职业转型 Skill，基于 Agent Skills 开放标准构建。

## 已完成的工作

### 1. 核心文件结构 ✅

```
layoff-skill/
├── SKILL.md                    # 唯一入口（YAML frontmatter + Markdown）
├── README.md                   # 项目说明文档
├── LICENSE                     # MIT 许可证
├── requirements.txt            # Python 依赖
├── .gitignore                  # Git 忽略文件
├── PROJECT_SUMMARY.md          # 本文档
├── scripts/                    # Python 脚本
│   ├── risk_assessor.py       # 双轴风险诊断模块
│   ├── path_ranker.py         # 转型路径匹配与排序模块
│   └── test_system.py         # 系统测试脚本
├── templates/                  # 对话/输出模板
│   ├── intake_minimal.md      # 最小必要画像采集
│   ├── action_plan_template.md # 行动计划模板
│   ├── report_light.md        # 轻量模式报告
│   ├── report_standard.md     # 标准模式报告
│   └── report_deep.md         # 深度模式报告
├── references/                 # 长文档
│   ├── plugin_schema.md       # 插件数据格式规范
│   └── disclaimer_full.md     # 完整免责声明
└── data/                       # 插件数据
    ├── industry_impact.csv    # 行业 AI 影响度数据
    ├── industry_plugins/      # 行业插件（3个）
    │   ├── customer_service.json
    │   ├── tech.json
    │   └── default.json
    ├── region_plugins/        # 地区插件（2个）
    │   ├── china_tier1.json
    │   └── default.json
    └── transition_paths/      # 转型路径插件（2个）
        ├── customer_service.json
        └── software_dev.json
```

### 2. 核心功能实现 ✅

#### 2.1 双轴风险诊断
- **风险暴露**：基于行业和岗位评估 AI 替代风险
- **行动紧迫度**：基于就业状态、财务缓冲、家庭负担评估
- **3×3 矩阵定位**：提供精准的策略建议

#### 2.2 转型路径匹配
- **插件化架构**：行业、地区、转型路径三类插件
- **权重调整**：根据年龄和财务缓冲动态调整推荐优先级
- **分级输出**：轻量/标准/深度三种模式

#### 2.3 最小必要画像
- **必填仅 4 项**：岗位、行业、地区、状态
- **强可选 2 项**：年龄段、财务缓冲
- **弱可选**：技术栈、性别、家庭负担等

### 3. 示例数据 ✅

#### 3.1 行业插件
- ✅ 客户服务（customer_service.json）
- ✅ 互联网/科技（tech.json）
- ✅ 默认行业（default.json）

#### 3.2 地区插件
- ✅ 中国一线城市（china_tier1.json）
- ✅ 默认地区（default.json）

#### 3.3 转型路径插件
- ✅ 客户服务转型路径（2条路径）
  - AI 训练师/数据标注师
  - 客户成功经理
- ✅ 软件开发转型路径（2条路径）
  - AI 应用开发工程师
  - 全栈工程师

### 4. 测试验证 ✅

运行 `python3 scripts/test_system.py` 验证：
- ✅ 风险诊断功能正常
- ✅ 路径匹配功能正常
- ✅ 权重调整功能正常
- ✅ 数据加载功能正常

## 测试结果示例

### 案例 1：客服专员（已被裁员，财务紧张）
- **风险暴露**：high (8.6/10)
- **行动紧迫度**：high (9.1/10)
- **矩阵位置**：高风险暴露 × 高紧迫度
- **建议策略**：紧急行动
- **推荐路径**：
  1. AI 训练师/数据标注师（评分 10.00）
  2. 客户成功经理（评分 5.60）

### 案例 2：后端开发（在职预警，财务稳定）
- **风险暴露**：medium (6.5/10)
- **行动紧迫度**：low (3.9/10)
- **矩阵位置**：中风险暴露 × 低紧迫度
- **建议策略**：持续学习
- **推荐路径**：
  1. AI 应用开发工程师（评分 10.00）
  2. 全栈工程师（评分 10.00）

## 设计亮点

### 1. 产品稳健性
- ✅ 明确边界声明（不替代法律/心理咨询）
- ✅ 失败降级策略（插件缺失时使用默认值）
- ✅ 情绪高危检测（自动输出援助热线）
- ✅ 最小必要画像（尊重隐私）

### 2. 技术架构
- ✅ 渐进式加载（SKILL.md → 子文件）
- ✅ 插件化收敛（MVP 仅三个核心插件）
- ✅ 规则模块（年龄/财务用权重参数，不拆成大量 JSON）
- ✅ 双轴诊断（避免单一评级的粗糙）

### 3. 用户体验
- ✅ 分级输出（轻量/标准/深度）
- ✅ 情绪检测（自动切换模式）
- ✅ 本地化资源（地区插件提供具体政策和联系方式）
- ✅ 可操作性（具体的学习路径和求职策略）

## 下一步工作

### MVP 扩展（优先级：高）
1. **补充行业插件**：
   - [ ] 零售/电商（retail.json）
   - [ ] 翻译/本地化（translation.json）
   - [ ] 行政/文秘（administrative.json）

2. **补充地区插件**：
   - [ ] 中国新一线城市（china_new_tier1.json）
   - [ ] 中国二三线城市（china_tier2_3.json）
   - [ ] 美国（us_national.json）
   - [ ] 德国（de_national.json）
   - [ ] 新加坡（sg_national.json）

3. **补充转型路径插件**：
   - [ ] 前端开发（frontend_dev.json）
   - [ ] 翻译（translator.json）
   - [ ] 行政（administrative.json）

### 功能增强（优先级：中）
4. **AI 集成**：
   - [ ] 将 SKILL.md 集成到 Claude Code/Kiro
   - [ ] 实现对话式画像采集
   - [ ] 实现报告自动生成

5. **数据完善**：
   - [ ] 补充更多成功案例
   - [ ] 补充更多学习资源链接
   - [ ] 补充更多本地化政策信息

### 社区建设（优先级：低）
6. **开源发布**：
   - [ ] 在 GitHub 建立仓库
   - [ ] 编写贡献指南
   - [ ] 建立 Issue 模板

7. **社区贡献**：
   - [ ] 邀请社区贡献新插件
   - [ ] 建立插件审核流程
   - [ ] 定期更新数据

## 使用方法

### 1. 安装依赖
```bash
pip3 install -r requirements.txt
```

### 2. 运行测试
```bash
python3 scripts/test_system.py
```

### 3. 集成到 AI 助手

#### Claude Code
```bash
# 安装到当前项目
mkdir -p .claude/skills
cp -r /path/to/ai-transition-compass .claude/skills/

# 或全局安装
cp -r /path/to/ai-transition-compass ~/.claude/skills/
```

#### Kiro
```bash
mkdir -p ~/.kiro/skills
cp -r /path/to/ai-transition-compass ~/.kiro/skills/
```

### 4. 使用 Skill
在 AI 助手中输入：
```
/ai-transition-compass
```

## 技术栈

- **语言**：Python 3.9+
- **数据格式**：JSON, CSV, Markdown
- **标准**：Agent Skills 开放标准
- **依赖**：
  - pyyaml>=6.0
  - pandas>=2.0.0
  - numpy>=1.24.0

## 许可证

MIT License © AI Transition Compass Team

## 致谢

- 参考项目：[colleague-skill](https://github.com/titanwings/colleague-skill)
- 标准规范：[AgentSkills](https://agentskills.io)

---

**项目状态**：MVP 完成 ✅  
**最后更新**：2026-05-23  
**版本**：v0.1.0
