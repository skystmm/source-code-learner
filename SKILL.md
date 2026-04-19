---
name: source-code-learner
description: |
  📖 源码自主学习 Skill - 让 AI 自主阅读、理解和沉淀源码知识！
  基于 AutoResearch 理念，实现从"人类讲解"到"AI 自学"的转变。
  支持项目结构分析、核心模块理解、设计模式识别、知识笔记生成。
  触发词: 源码阅读、学习源码、阅读代码、理解代码、source code、code learning。
version: 0.1.0
author: OpenClaw
---

# 📖 Source Code Learner - 源码自主学习

让 AI 自主阅读源码，理解架构，沉淀知识。

## 核心理念

```
用户提供源码 → AI 自主探索 → 结构化理解 → 知识沉淀
```

**灵感来源：** Karpathy 的 AutoResearch

> "AI 研究 AI，让研究过程自动化"
> 
> 我们扩展为：**"AI 学习代码，让理解过程自动化"**

---

## 与传统方式的区别

| 方式 | 流程 | 问题 |
|------|------|------|
| **传统** | 人类阅读 → 人工讲解 → AI 接收 | 费时、不完整、依赖人类理解 |
| **自主学习** | AI 直接阅读 → 自主分析 → 生成笔记 | 高效、完整、独立理解 |

**优势：**
- 不依赖人类的理解深度
- AI 直接理解原汁原味的代码逻辑
- 可持续迭代、补充、深化
- 知识沉淀可复用

---

## 应用场景

### 1. 新项目快速上手

```
目标: 快速理解陌生项目的核心逻辑
输出: 项目结构图 + 核心模块笔记 + 入口指南
```

### 2. 设计模式学习

```
目标: 学习优秀项目的设计模式
输出: 模式识别 + 原理分析 + 应用示例
```

### 3. 架构决策理解

```
目标: 理解项目的架构设计决策
输出: 决策背景 + 设计权衡 + 替代方案分析
```

### 4. 源码调试准备

```
目标: 为调试/修改代码做准备
输出: 关键路径分析 + 数据流图 + 修改风险评估
```

### 5. 技术面试准备

```
目标: 深度理解开源项目技术细节
输出: 核心原理 + 实现细节 + 可能的面试问题
```

---

## 自主学习流程

```
┌─────────────────────────────────────────────────────────────┐
│              源码自主学习流程                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   ┌─────────────────────────────────────────────────────┐  │
│   │  PHASE 1: 探索 (Explore)                             │  │
│   │                                                     │  │
│   │   1. 📂 项目结构扫描                                 │  │
│   │      - 目录树分析                                    │  │
│   │      - 文件类型统计                                  │  │
│   │      - 入口文件识别                                  │  │
│   │                                                     │  │
│   │   2. 🏷️ 技术栈识别                                   │  │
│   │      - package.json / requirements.txt              │  │
│   │      - import 语句分析                               │  │
│   │      - 框架特征识别                                  │  │
│   │                                                     │  │
│   │   3. 📊 依赖关系图                                   │  │
│   │      - import/require 关系                          │  │
│   │      - 模块调用链                                    │  │
│   │      - 核心依赖识别                                  │  │
│   │                                                     │  │
│   └─────────────────────┬───────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│   ┌─────────────────────────────────────────────────────┐  │
│   │  PHASE 2: 深入 (Deep Dive)                           │  │
│   │                                                     │  │
│   │   4. 🎯 核心模块定位                                 │  │
│   │      - 根据目录名/文件名推断                         │  │
│   │      - 根据调用频率排序                              │  │
│   │      - 根据注释/文档标记                             │  │
│   │                                                     │  │
│   │   5. 📖 核心文件精读                                 │  │
│   │      - 逐函数/逐类分析                               │  │
│   │      - 数据流追踪                                    │  │
│   │      - 关键算法理解                                  │  │
│   │                                                     │  │
│   │   6. 🔍 设计模式识别                                 │  │
│   │      - 单例/工厂/观察者/策略...                      │  │
│   │      - 模式应用场景                                  │  │
│   │      - 模式实现细节                                  │  │
│   │                                                     │  │
│   └─────────────────────┬───────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│   ┌─────────────────────────────────────────────────────┐  │
│   │  PHASE 3: 沉淀 (Document)                            │  │
│   │                                                     │  │
│   │   7. 📝 知识笔记生成                                 │  │
│   │      - 项目概览笔记                                  │  │
│   │      - 核心模块笔记                                  │  │
│   │      - 设计模式笔记                                  │  │
│   │                                                     │  │
│   │   8. 🗺️ 架构图绘制                                   │  │
│   │      - 模块关系图                                    │  │
│   │      - 数据流图                                      │  │
│   │      - 时序图（如需要）                              │  │
│   │                                                     │  │
│   │   9. 💡 学习建议                                     │  │
│   │      - 推荐深入方向                                  │  │
│   │      - 相关项目推荐                                  │  │
│   │      - 实践建议                                      │  │
│   │                                                     │  │
│   └─────────────────────┬───────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│   ┌─────────────────────────────────────────────────────┐  │
│   │  PHASE 4: 迭代 (Iterate)                             │  │
│   │                                                     │  │
│   │   10. 🔄 持续深化                                    │  │
│   │       - 用户提问 → 定向深入                          │  │
│   │       - 发现问题 → 补充分析                          │  │
│   │       - 更新笔记                                     │  │
│   │                                                     │  │
│   └─────────────────────────────────────────────────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 使用方式

### 方式一：指定本地项目

```
帮我学习 ~/projects/my-project 的源码，
重点关注核心模块和设计模式。
```

### 方式二：指定 GitHub 项目

```
帮我学习 https://github.com/user/repo 的源码，
先 clone 到本地，然后开始自主学习。
```

### 方式三：指定具体文件

```
帮我深入学习 ~/projects/my-project/src/core.py，
理解其中的算法实现和数据流。
```

### 方式四：定向深入

```
我在学习 ~/projects/my-project，
帮我深入理解其中的 [模块名]，
解释设计决策和实现细节。
```

---

## 输出格式

### 项目概览笔记

保存到 `document/build_base/[project-name]/overview.md`：

```markdown
# [项目名] 源码概览

## 项目简介
[一句话描述项目用途]

## 技术栈
- 语言: Python 3.10
- 框架: FastAPI
- 核心依赖: redis, sqlalchemy, pydantic

## 目录结构
```
src/
├── api/          # API 路由
├── core/         # 核心逻辑
├── models/       # 数据模型
├── services/     # 业务服务
└── utils/        # 工具函数
```

## 入口文件
- 主入口: `src/main.py`
- 配置入口: `src/config.py`

## 核心模块
1. **core/engine.py** - 核心处理引擎
2. **services/processor.py** - 业务处理器
3. **models/schema.py** - 数据模型定义

## 模块依赖图
[ASCII 图或 Mermaid 图]

## 快速上手指南
1. 从 `src/main.py` 入口开始
2. 理解 `core/engine.py` 的核心逻辑
3. 查看 `services/processor.py` 的业务流程
```

### 核心模块笔记

保存到 `document/build_base/[project-name]/modules/[module-name].md`：

```markdown
# [模块名] 深入理解

## 模块职责
[一句话描述模块职责]

## 核心类/函数

### Class: Engine
- **职责**: 处理核心业务逻辑
- **依赖**: Processor, Config
- **关键方法**:
  - `run()` - 执行主流程
  - `process()` - 处理数据
  - `validate()` - 验证输入

### Function: calculate_score
- **职责**: 计算评分
- **算法**: 使用加权平均
- **输入**: List[Dict]
- **输出**: float

## 数据流
```
Input → validate() → process() → calculate_score() → Output
```

## 设计模式
- **工厂模式**: `EngineFactory.create()`
- **策略模式**: `ProcessorStrategy` 选择处理策略

## 关键代码片段
```python
# 核心算法实现
def calculate_score(data):
    weights = get_weights()
    return sum(d['value'] * weights[d['type']] for d in data)
```

## 设计决策分析
- 为什么用工厂模式？
  - 需要根据配置动态创建不同 Engine
  - 便于扩展新 Engine 类型

## 潜在改进点
- 可添加缓存层提升性能
- 错误处理可更细粒度
```

### 设计模式笔记

保存到 `document/build_base/[project-name]/patterns/[pattern-name].md`：

```markdown
# [模式名] 应用分析

## 模式简介
[设计模式的基本概念]

## 项目中的应用
- **位置**: `src/factory/engine_factory.py`
- **用途**: 根据配置创建不同类型的 Engine

## 实现细节
```python
class EngineFactory:
    @staticmethod
    def create(engine_type: str) -> Engine:
        if engine_type == 'default':
            return DefaultEngine()
        elif engine_type == 'advanced':
            return AdvancedEngine()
        raise ValueError(f"Unknown type: {engine_type}")
```

## 应用场景
- 需要动态选择实现
- 避免客户端知道具体实现类
- 便于扩展新实现

## 替代方案
- 可用依赖注入替代
- 可用配置映射替代

## 相关模块
- `Engine` - 工厂创建的产品
- `Config` - 决定工厂行为的配置

## 学习价值
- 理解工厂模式的典型应用
- 学习如何扩展工厂（添加新 Engine）
```

---

## 自主学习深度控制

| 模式 | 深度 | 输出 | 时间 |
|------|------|------|------|
| **概览模式** | 目录结构 + 技术栈 + 入口 | overview.md | 5-10 分钟 |
| **标准模式** | 概览 + 3-5 核心模块 | overview + modules | 20-30 分钟 |
| **深度模式** | 标准 + 设计模式 + 数据流 | 全套笔记 | 40-60 分钟 |
| **定向模式** | 用户指定模块深入 | 单模块深度笔记 | 10-20 分钟 |

---

## 执行约束

### 文件大小限制

- 单文件不超过 100KB，使用 `head -c 10000` 截断
- 优先读取核心文件，跳过测试/配置文件
- 使用 `find` + `head` 组合控制输出

### 读取顺序

```
1. README.md / package.json / requirements.txt
2. 入口文件 (main.py / index.js / app.py)
3. 核心目录 (core / src / lib)
4. 配置文件 (config / settings)
5. 工具/辅助文件
```

### 知识沉淀位置

笔记保存路径可配置，支持以下方式：

#### 方式一：默认路径
```
document/build_base/[project-name]/
├── overview.md              # 项目概览
├── modules/                 # 核心模块笔记
│   ├── engine.md
│   └── ...
├── patterns/                # 设计模式笔记
│   ├── factory.md
│   └── ...
└── architecture.md          # 架构分析
```

#### 方式二：用户指定路径
```
用户: 帮我学习 ~/project/src，笔记保存到 ~/notes/my-project/
```

#### 方式三：环境变量配置
创建 `~/.openclaw/skills/source-code-learner/config.json`：
```json
{
  "output_path": "~/notes/source-code",
  "default_depth": "standard"
}
```

#### 方式四：Obsidian vault 集成
```
用户: 帮我学习源码，笔记保存到我的 Obsidian vault
路径: ~/obsidian-vault/00-raw/source-code/
```

**路径选择优先级**：用户指定 > config.json > 默认路径

---

## 与其他 Skill 协作

### + self-evolving

```
source-code-learner 理解代码
→ self-evolving 基于理解优化代码
→ 形成闭环：理解 → 改进 → 再理解
```

### + self-improvement

```
source-code-learner 发现代码问题
→ self-improvement 记录改进建议
→ 供后续参考
```

### + deepwiki

```
deepwiki 查询项目文档
→ source-code-learner 结合文档理解代码
→ 文档 + 源码 双重理解
```

---

## 实战案例

### 案例 1: 学习 OpenClaw 源码

```
用户: 帮我学习 OpenClaw 的源码

Agent:
1. 扫描 ~/.npm-global/lib/node_modules/openclaw
2. 识别技术栈: TypeScript, Node.js
3. 找到入口: src/cli.ts
4. 分析核心模块: gateway, session, skill
5. 生成笔记到 document/build_base/openclaw/
```

### 案例 2: 学习特定算法实现

```
用户: 深入理解 ~/project/src/algo/sort.py 中的排序算法

Agent:
1. 读取 sort.py
2. 分析算法实现
3. 理解数据流和边界条件
4. 生成深度笔记
5. 提供优化建议
```

### 案例 3: 设计模式学习

```
用户: 学习 Vue.js 源码中的响应式设计模式

Agent:
1. Clone vuejs/core
2. 定位响应式相关文件
3. 分析 Observer/Dep/Watcher 实现
4. 理解依赖收集机制
5. 生成设计模式笔记
```

---

## 快速开始模板

### 用户请求模板

```markdown
帮我学习 [项目路径/URL] 的源码

[可选参数]:
- 深度: 概览/标准/深度
- 关注点: [特定模块/设计模式]
- 目标: [理解架构/调试准备/面试准备]
```

### Agent 响应模板

```markdown
开始源码自主学习...

## PHASE 1: 探索
- 项目结构: ...
- 技术栈: ...
- 入口文件: ...

## PHASE 2: 深入
- 核心模块: ...
- 关键实现: ...
- 设计模式: ...

## PHASE 3: 沉淀
- 笔记位置: document/build_base/[project]/
- 核心发现: ...

## PHASE 4: 迭代建议
- 推荐深入: ...
- 相关项目: ...
```

---

## 未来演进

### Phase 1: 基础阅读 (当前)
- 目录结构分析
- 核心文件精读
- 设计模式识别

### Phase 2: 深度理解
- 数据流追踪
- 算法复杂度分析
- 性能瓶颈识别

### Phase 3: 知识网络
- 跨项目知识关联
- 技术演进历史
- 最佳实践库

### Phase 4: 自主研究
- 发现未知的优秀实践
- 提出新设计建议
- 生成改进 PR

---

## 灵感来源

**Karpathy AutoResearch** (https://github.com/karpathy/autoresearch)

> "The AI researches the AI. The research loop is automated."
> 
> 我们将其扩展为：

> **"AI 学习代码，让理解过程自动化"**
> 
> 从"人类讲解"到"AI 自学"

---

Made with 📖 for OpenClaw
Inspired by Karpathy's AutoResearch