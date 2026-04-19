# 📖 Source Code Learner

> 基于 AutoResearch 理念的源码自主学习 Skill

让 AI 自主阅读、理解和沉淀源码知识。

## 🎯 核心理念

```
用户提供源码 → AI 自主探索 → 结构化理解 → 知识沉淀
```

从"人类讲解"到"AI 自学"，让 AI 直接理解原汁原味的代码逻辑。

## ✨ 核心功能

| 功能 | 说明 |
|------|------|
| **项目结构分析** | 自动扫描目录、识别技术栈、定位入口 |
| **核心模块精读** | 逐类/逐函数分析，理解数据流和算法 |
| **设计模式识别** | 自动识别 Factory/Singleton/Strategy 等模式 |
| **知识笔记生成** | 自动生成结构化笔记，沉淀知识库 |
| **路径可配置** | 支持用户指定、环境变量、Obsidian 集成 |

## 🚀 快速开始

### 学习本地项目

```
帮我学习 ~/projects/my-project 的源码
```

### 学习 GitHub 项目

```
帮我学习 https://github.com/user/repo 的源码
```

### 定向深入

```
深入理解 ~/project/src/core/engine.py 的算法实现
```

## 📂 输出结构

笔记自动保存到 `document/build_base/[project-name]/`：

```
langchain/
├── overview.md              # 项目概览
├── architecture.md          # 架构分析
├── modules/                 # 核心模块笔记
│   ├── runnable.md
│   ├── language_models.md
│   └── ...
└── patterns/                # 设计模式笔记
    ├── composition.md
    ├── factory.md
    └── ...
```

## 🔧 配置方式

### 方式一：默认路径

自动保存到 `document/build_base/[project-name]/`

### 方式二：用户指定

```
帮我学习源码，笔记保存到 ~/notes/my-project/
```

### 方式三：配置文件

创建 `~/.openclaw/skills/source-code-learner/config.json`：

```json
{
  "output_path": "~/notes/source-code",
  "default_depth": "standard"
}
```

### 方式四：Obsidian 集成

```
笔记保存到 ~/obsidian-vault/00-raw/source-code/
```

## 📊 学习深度控制

| 模式 | 深度 | 输出 | 时间 |
|------|------|------|------|
| **概览模式** | 目录结构 + 技术栈 + 入口 | overview.md | 5-10 分钟 |
| **标准模式** | 概览 + 3-5 核心模块 | overview + modules | 20-30 分钟 |
| **深度模式** | 标准 + 设计模式 + 数据流 | 全套笔记 | 40-60 分钟 |
| **定向模式** | 用户指定模块深入 | 单模块深度笔记 | 10-20 分钟 |

## 🎨 设计模式识别

自动识别常见设计模式：

| 模式类型 | 识别模式 |
|---------|---------|
| **创建型** | Factory, Singleton, Builder |
| **结构型** | Adapter, Decorator, Proxy |
| **行为型** | Observer, Strategy, Command |
| **Python 特有** | Context Manager, Dependency Injection |

## 📝 实战案例

### 案例：学习 LangChain

```
用户: 学习一下 https://github.com/langchain-ai/langchain

Agent:
1. Clone 项目到 /tmp
2. 扫描目录结构 → Monorepo + 分层设计
3. 定位核心模块 → Runnable, LanguageModels
4. 精读核心文件 → 理解组合模式和类型推断
5. 生成笔记到 document/build_base/langchain/
```

**生成内容**：
- `overview.md` - 项目概览、技术栈
- `modules/runnable.md` - Runnable 核心抽象分析
- `modules/language_models.md` - 语言模型抽象分析
- `patterns/composition.md` - 组合模式应用分析
- `architecture.md` - 分层架构分析

## 🔗 相关资源

- [设计模式参考](references/design-patterns.md)
- [模块笔记模板](assets/module-template.md)
- [结构分析脚本](scripts/analyze_structure.py)

## 📦 Skill 结构

```
source-code-learner/
├── SKILL.md              # 核心指令（16KB）
├── README.md             # 使用指南
├── config.json.example   # 配置模板
├── scripts/
│   └── analyze_structure.py
├── references/
│   └── design-patterns.md
└── assets/
│   └── module-template.md
```

## 🤝 与其他 Skill 协作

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

## 🌟 灵感来源

**Karpathy AutoResearch** (https://github.com/karpathy/autoresearch)

> "The AI researches the AI. The research loop is automated."

我们将其扩展为：

> **"AI 学习代码，让理解过程自动化"**

---

## 📄 License

MIT

Made with 📖 for OpenClaw