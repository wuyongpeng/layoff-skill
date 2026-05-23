# 快速开始指南

## 5 分钟快速体验裁员.skill (layoff-skill)

### 步骤 1：验证安装

```bash
# 进入项目目录
cd /Users/wuu/src/layoff-skill

# 安装依赖（可选，核心功能不需要）
pip3 install -r requirements.txt

# 运行测试
python3 scripts/test_system.py
```

如果看到 `✅ 所有测试完成！`，说明系统正常。

---

### 步骤 2：了解核心概念

#### 双轴风险诊断

裁员.skill 使用两个维度评估您的情况：

| 维度 | 说明 | 评级 |
|------|------|------|
| **风险暴露** | 您的岗位被 AI 重塑的可能性 | 高/中/低 |
| **行动紧迫度** | 您需要多快采取行动 | 高/中/低 |

这两个维度组成一个 3×3 矩阵，为您提供精准的策略建议。

#### 三种输出模式

| 模式 | 适用场景 | 输出内容 |
|------|---------|----------|
| **轻量** | 刚被裁员、情绪焦虑 | 1 条路径 + 今日 3 件事 |
| **标准** | 信息较全、状态稳定 | 2 条路径 + 30 天计划 |
| **深度** | 主动请求详情 | 完整分析 + 90 天计划 |

---

### 步骤 3：手动测试（Python）

创建一个测试文件 `my_test.py`：

```python
from scripts.risk_assessor import RiskAssessor
from scripts.path_ranker import PathRanker

# 定义您的画像
my_profile = {
    'role': '您的岗位',           # 例如：'客服专员'
    'industry': 'customer_service', # 行业代码
    'region': 'china_tier1',        # 地区代码
    'status': 'laid_off',           # 当前状态
    'age_group': '31-40',           # 年龄段
    'financial_buffer': '0-3'       # 财务缓冲
}

# 风险诊断
assessor = RiskAssessor(data_dir='data')
diagnosis = assessor.generate_diagnosis(my_profile)

print(f"风险暴露: {diagnosis['risk_exposure']['level']}")
print(f"行动紧迫度: {diagnosis['urgency']['level']}")
print(f"建议策略: {diagnosis['matrix']['strategy']}")

# 路径匹配
ranker = PathRanker(data_dir='data')
report = ranker.generate_path_report(my_profile, output_mode='standard')

print(f"\n推荐路径:")
for i, path in enumerate(report['paths'], 1):
    print(f"{i}. {path['path_name']} (评分: {path['adjusted_score']:.1f})")
```

运行：
```bash
python3 my_test.py
```

---

### 步骤 4：集成到 AI 助手

#### 方法 A：Claude Code

```bash
# 全局安装（推荐）
mkdir -p ~/.claude/skills
cp -r /Users/wuu/src/layoff-skill ~/.claude/skills/layoff-skill

# 或项目级安装
mkdir -p .claude/skills
cp -r /Users/wuu/src/layoff-skill .claude/skills/layoff-skill
```

在 Claude Code 中使用：
```
/layoff-skill
```

#### 方法 B：Kiro

```bash
mkdir -p ~/.kiro/skills
cp -r /Users/wuu/src/layoff-skill ~/.kiro/skills/layoff-skill
```

在 Kiro 中使用：
```
/layoff-skill
```

---

### 步骤 5：自定义数据

#### 添加新的行业插件

1. 复制 `data/industry_plugins/default.json`
2. 重命名为 `your_industry.json`
3. 修改内容（参考 `references/plugin_schema.md`）
4. 在 `data/industry_impact.csv` 中添加对应行

#### 添加新的地区插件

1. 复制 `data/region_plugins/default.json`
2. 重命名为 `your_region.json`
3. 填写本地化政策和资源信息

#### 添加新的转型路径

1. 复制 `data/transition_paths/customer_service.json`
2. 重命名为 `your_role.json`
3. 定义转型路径（参考 `references/plugin_schema.md`）

---

## 常见问题

### Q1: 如何修改输出语言？

A: 所有模板文件都在 `templates/` 目录下，直接编辑即可。

### Q2: 如何调整权重参数？

A: 在转型路径插件的 `weight_adjustments` 字段中修改：

```json
"weight_adjustments": {
  "age_20_30": 1.2,      // 20-30 岁权重
  "age_31_40": 1.0,      // 31-40 岁权重（基准）
  "age_41_50": 0.8,      // 41-50 岁权重
  "age_50_plus": 0.5,    // 50+ 岁权重
  "financial_buffer_0_3": 0.8,    // 0-3 个月缓冲
  "financial_buffer_4_12": 1.0,   // 4-12 个月缓冲
  "financial_buffer_13_plus": 1.2 // 13+ 个月缓冲
}
```

### Q3: 如何添加新的评估维度？

A: 修改 `scripts/risk_assessor.py` 和 `scripts/path_ranker.py`，添加新的评分逻辑。

### Q4: 数据从哪里来？

A: 当前数据为示例数据。建议：
- 行业数据：参考行业报告、研究机构数据
- 地区数据：查询当地政府官网
- 转型案例：收集真实用户反馈

---

## 下一步

- 📖 阅读 [README.md](README.md) 了解项目详情
- 🔧 查看 [references/plugin_schema.md](references/plugin_schema.md) 学习数据格式
- 🚀 查看 [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) 了解项目进展
- 💡 提交 Issue 或 PR 贡献您的想法

---

**祝您转型顺利！** 🎯
