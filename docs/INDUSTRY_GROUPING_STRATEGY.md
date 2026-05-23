# 行业插件分组策略

**更新时间**：2026-05-23  
**参考标准**：
- [Will Robots Take My Job - SOC 分类](https://willrobotstakemyjob.com/directory)
- [中国就业市场AI影响分析](https://madeye.github.io/jobs/)
- 国家统计局职业分类

---

## 🎯 分组原则

### 为什么要分组？

1. **避免文件碎片化**：不要为每个细分岗位创建单独的 JSON
2. **便于维护**：一个大类下的多个岗位共享相似的转型路径
3. **符合用户认知**：用户通常按大类搜索，而非细分岗位
4. **参考国际标准**：借鉴 SOC（Standard Occupational Classification）

### 分组标准

**同一组的岗位应满足**：
- 工作性质相似
- AI 影响程度接近
- 转型路径有重叠
- 技能要求相近

---

## 📊 新的分组方案（10大类）

基于 AI 影响度和中国就业市场特点，我们将职业分为 10 大类：

### 1. 办公与行政支持 (Office & Administrative Support)
**文件名**：`office_administrative.json`  
**AI 影响评分**：8.5-9.0（极高）  
**就业人数**：约3000万

**包含岗位**：
- 数据录入员
- 行政文员
- 档案管理员
- 前台接待
- 秘书/助理
- 办公室文员

**共同特点**：
- 重复性任务多
- 易被 RPA 和 AI 替代
- 转型方向：数据分析、流程优化、行政管理

---

### 2. 财务与会计 (Finance & Accounting)
**文件名**：`finance_accounting.json`  
**AI 影响评分**：7.0-8.5（高到极高）  
**就业人数**：约2000万

**包含岗位**：
- 出纳
- 基础会计/记账员
- 应收应付会计
- 成本会计
- 税务会计
- 财务分析师（初级）

**共同特点**：
- 基础岗位自动化程度高
- 高级岗位需要专业判断
- 转型方向：财务分析、管理会计、税务筹划

---

### 3. 客户服务与销售 (Customer Service & Sales)
**文件名**：`customer_service_sales.json`  
**AI 影响评分**：7.5-9.0（高到极高）  
**就业人数**：约3000万

**包含岗位**：
- 在线客服
- 电话客服
- 呼叫中心专员
- 电话销售/电销
- 零售销售员
- 客户支持专员

**共同特点**：
- AI 客服和自动化销售快速普及
- 标准化对话易被替代
- 转型方向：客户成功、大客户销售、销售运营

---

### 4. 内容与媒体 (Content & Media)
**文件名**：`content_media.json`  
**AI 影响评分**：6.5-8.5（中高到极高）  
**就业人数**：约1000万

**包含岗位**：
- 翻译/译员
- 内容审核员
- 文案编辑（初级）
- 图像编辑
- 视频编辑（基础）
- 数据标注员

**共同特点**：
- AI 生成内容快速发展
- 基础编辑工作被替代
- 转型方向：创意指导、AI 训练师、内容策略

---

### 5. 信息技术 (Information Technology)
**文件名**：`information_technology.json`  
**AI 影响评分**：5.0-7.5（中到高）  
**就业人数**：约500万

**包含岗位**：
- 软件开发（前端/后端/全栈）
- 软件测试/QA
- 运维工程师
- 技术支持
- 数据库管理员
- 网络管理员

**共同特点**：
- AI 辅助编程和测试
- 基础岗位压力大，高级岗位需求增加
- 转型方向：AI 应用开发、架构师、DevOps

---

### 6. 市场营销与运营 (Marketing & Operations)
**文件名**：`marketing_operations.json`  
**AI 影响评分**：5.5-7.0（中到高）  
**就业人数**：约1500万

**包含岗位**：
- 市场营销专员（执行层）
- 新媒体运营
- 电商运营
- 社群运营
- 活动策划（执行）
- SEO/SEM 专员

**共同特点**：
- 执行层工作部分自动化
- 策略和创意仍需人工
- 转型方向：增长黑客、数据驱动营销、品牌策略

---

### 7. 人力资源与法律 (HR & Legal)
**文件名**：`hr_legal.json`  
**AI 影响评分**：5.0-7.0（中到高）  
**就业人数**：约800万

**包含岗位**：
- 招聘专员
- 人事专员
- 薪酬福利专员
- 法律助理
- 合规专员
- 行政人事

**共同特点**：
- 流程性工作可自动化
- 人际互动和判断仍需人工
- 转型方向：人才发展、HRBP、法律科技

---

### 8. 教育与培训 (Education & Training)
**文件名**：`education_training.json`  
**AI 影响评分**：4.0-5.5（中等）  
**就业人数**：约2000万

**包含岗位**：
- 在线教师
- 培训师
- 课程顾问
- 教学设计师
- 教务管理
- 学科辅导老师

**共同特点**：
- AI 辅助教学但难以完全替代
- 个性化和情感支持是核心
- 转型方向：教学设计、课程开发、教育科技

---

### 9. 零售与电商 (Retail & E-commerce)
**文件名**：`retail_ecommerce.json`  
**AI 影响评分**：5.0-7.0（中到高）  
**就业人数**：约5000万

**包含岗位**：
- 零售店员
- 收银员
- 理货员
- 电商客服
- 仓库管理员
- 配送协调员

**共同特点**：
- 自动化和无人化趋势明显
- 但体验和服务仍需人工
- 转型方向：零售管理、供应链、新零售

---

### 10. 产品与设计 (Product & Design)
**文件名**：`product_design.json`  
**AI 影响评分**：4.0-6.0（中等）  
**就业人数**：约300万

**包含岗位**：
- 产品经理（初级）
- UI/UX 设计师
- 平面设计师
- 交互设计师
- 产品运营
- 用户研究员

**共同特点**：
- AI 辅助设计和原型
- 但创意和用户洞察难以替代
- 转型方向：高级产品经理、产品战略、AI 产品经理

---

## 🔄 与原方案对比

### 原方案（细分）
- 15个行业插件
- 每个细分岗位一个文件
- 例如：translation.json, data_entry.json, accounting_basic.json

### 新方案（分组）
- 10个行业插件
- 每个大类包含多个相关岗位
- 例如：office_administrative.json 包含数据录入、文员、档案管理等

### 优势对比

| 维度 | 原方案 | 新方案 |
|------|--------|--------|
| **文件数量** | 15个 | 10个 |
| **维护成本** | 高（每个岗位单独维护） | 低（大类统一维护） |
| **用户体验** | 需要精确匹配岗位 | 模糊匹配即可 |
| **扩展性** | 差（新增岗位需新建文件） | 好（新增岗位加入现有大类） |
| **转型路径** | 重复度高 | 共享度高 |

---

## 📋 实施计划

### 第一步：重构现有插件

**需要合并的文件**：

1. **office_administrative.json** ← 合并
   - data_entry.json（数据录入）
   - administrative.json（行政文秘）

2. **finance_accounting.json** ← 合并
   - accounting_basic.json（基础会计）

3. **customer_service_sales.json** ← 合并
   - customer_service.json（客服）
   - telesales.json（电话销售，待创建）

4. **content_media.json** ← 合并
   - translation.json（翻译）
   - content_moderation.json（内容审核，待创建）
   - media_editing.json（图像/视频编辑，待创建）

5. **information_technology.json** ← 合并
   - tech.json（软件开发）
   - software_testing.json（软件测试，待创建）

### 第二步：创建新的大类插件

**需要新建的文件**：

6. **marketing_operations.json** ← 新建
   - 市场营销、新媒体运营、电商运营等

7. **hr_legal.json** ← 新建
   - 人力资源、法律助理等

8. **education_training.json** ← 新建
   - 在线教育、培训等

9. **retail_ecommerce.json** ← 新建
   - 零售、电商等

10. **product_design.json** ← 新建
    - 产品经理、设计师等

### 第三步：更新转型路径插件

**转型路径插件也需要对应调整**：
- 从细分岗位 → 大类岗位
- 例如：translator.json → content_media.json

---

## 🎯 新的优先级

基于分组后的覆盖人群和 AI 影响度：

| 优先级 | 大类 | 文件名 | AI影响 | 就业人数 |
|--------|------|--------|--------|---------|
| **1** | 客户服务与销售 | `customer_service_sales.json` | 极高 | 3000万 |
| **2** | 办公与行政支持 | `office_administrative.json` | 极高 | 3000万 |
| **3** | 财务与会计 | `finance_accounting.json` | 高 | 2000万 |
| **4** | 内容与媒体 | `content_media.json` | 高 | 1000万 |
| **5** | 零售与电商 | `retail_ecommerce.json` | 中高 | 5000万 |
| **6** | 信息技术 | `information_technology.json` | 中高 | 500万 |
| **7** | 市场营销与运营 | `marketing_operations.json` | 中 | 1500万 |
| **8** | 人力资源与法律 | `hr_legal.json` | 中 | 800万 |
| **9** | 教育与培训 | `education_training.json` | 中 | 2000万 |
| **10** | 产品与设计 | `product_design.json` | 中 | 300万 |

---

## 📝 数据结构调整

### 新的 JSON 结构

```json
{
  "category_name": "办公与行政支持",
  "category_code": "office_administrative",
  "ai_impact": {
    "overall_risk": "very_high",
    "risk_score": 8.5,
    "trend": "accelerating",
    "time_window": "1-2 years"
  },
  "roles": [
    {
      "role": "数据录入员",
      "risk_level": "very_high",
      "automation_percentage": 95,
      "employment": "约500万",
      "salary_range": "3000-6000元/月"
    },
    {
      "role": "行政文员",
      "risk_level": "very_high",
      "automation_percentage": 85,
      "employment": "约1500万",
      "salary_range": "4000-8000元/月"
    }
  ],
  "transition_opportunities": [
    {
      "direction": "数据分析师",
      "applicable_roles": ["数据录入员", "行政文员"],
      "demand": "very_high",
      "learning_curve": "medium"
    }
  ]
}
```

---

## ✅ 下一步行动

1. **立即执行**：重构现有 4 个插件为新的分组结构
2. **本周完成**：创建前 5 个优先级最高的大类插件
3. **下周完成**：创建剩余 5 个大类插件
4. **测试验证**：确保新结构正常工作

---

**裁员.skill Team**  
2026-05-23
