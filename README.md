# Hello Agent — 智能体学习笔记与代码练习

本仓库是 **[Datawhale《从零开始构建智能体》(Hello Agents)](https://github.com/datawhalechina/hello-agents)** 课程的个人学习笔记和代码训练记录。

## 课程概述

《Hello Agents》是 Datawhale 出品的智能体（AI Agent）入门教程，系统讲解智能体的核心概念、经典范式、框架开发与综合案例。课程共 15 个学习章节 + 1 个毕业设计，分为四大部分。

- **在线文档**: https://datawhalechina.github.io/hello-agents/
- **GitHub 仓库**: https://github.com/datawhalechina/hello-agents

---

## 项目结构

```
hello-agent-exercise/
├── README.md                    # 项目说明文档
│
├── part1-foundation/            # 第一部分：智能体与语言模型基础
│   ├── chapter01/               # 第1章 · 初识智能体
│   ├── chapter02/               # 第2章 · 智能体发展史
│   └── chapter03/               # 第3章 · 大语言模型基础
│
├── part2-building/              # 第二部分：构建你的大语言模型智能体
│   ├── chapter04/               # 第4章 · 智能体经典范式构建
│   ├── chapter05/               # 第5章 · 基于低代码平台的智能体搭建
│   ├── chapter06/               # 第6章 · 框架开发实践
│   └── chapter07/               # 第7章 · 从零构建智能体框架
│
├── part3-advanced/              # 第三部分：高级知识扩展
│   ├── chapter08/               # 第8章 · 记忆与检索增强生成
│   ├── chapter09/               # 第9章 · 上下文工程
│   ├── chapter10/               # 第10章 · 智能体通信协议
│   ├── chapter11/               # 第11章 · Agentic-RL 强化学习
│   └── chapter12/               # 第12章 · 智能体性能评估
│
├── part4-cases/                 # 第四部分：综合案例进阶
│   ├── chapter13/               # 第13章 · 智能旅行助手
│   ├── chapter14/               # 第14章 · 自动化深度研究智能体
│   └── chapter15/               # 第15章 · 构建赛博小镇
│
└── capstone/                    # 第五部分：毕业设计
    └── chapter16/               # 第16章 · 构建完整多智能体应用
```

每个章节目录包含：
- `notes.md` — 该章节的学习笔记
- `code/` — 该章节的代码练习

---

## 章节目录与学习进度

### 第一部分：智能体与语言模型基础

| 章节 | 标题 | 核心内容 | 状态 |
|------|------|----------|:----:|
| 第1章 | 初识智能体 | 智能体定义、类型、范式与应用场景 | ⬜ |
| 第2章 | 智能体发展史 | 从符号主义到 LLM 驱动的智能体演进 | ⬜ |
| 第3章 | 大语言模型基础 | Transformer、提示工程、主流 LLM 及其局限 | ⬜ |

### 第二部分：构建你的大语言模型智能体

| 章节 | 标题 | 核心内容 | 状态 |
|------|------|----------|:----:|
| 第4章 | 智能体经典范式构建 | ReAct、Plan-and-Solve、Reflection 的手动实现 | ⬜ |
| 第5章 | 基于低代码平台的智能体搭建 | Coze、Dify、n8n 等平台实战 | ⬜ |
| 第6章 | 框架开发实践 | AutoGen、AgentScope、LangGraph 等框架使用 | ⬜ |
| 第7章 | 从零构建智能体框架 | 自行设计并实现一个 Agent 框架 | ⬜ |

### 第三部分：高级知识扩展

| 章节 | 标题 | 核心内容 | 状态 |
|------|------|----------|:----:|
| 第8章 | 记忆与检索增强生成 | 记忆系统设计、RAG 架构与存储方案 | ⬜ |
| 第9章 | 上下文工程 | 持续交互中的情境理解与上下文管理 | ⬜ |
| 第10章 | 智能体通信协议 | MCP、A2A、ANP 等协议解析与对比 | ⬜ |
| 第11章 | Agentic-RL | 从 SFT 到 GRPO 的 LLM 训练实战 | ⬜ |
| 第12章 | 智能体性能评估 | 核心指标、基准测试与评估框架 | ⬜ |

### 第四部分：综合案例进阶

| 章节 | 标题 | 核心内容 | 状态 |
|------|------|----------|:----:|
| 第13章 | 智能旅行助手 | MCP 与多智能体协作的完整应用 | ⬜ |
| 第14章 | 自动化深度研究智能体 | DeepResearch Agent 复现与解析 | ⬜ |
| 第15章 | 构建赛博小镇 | Agent 与游戏结合，模拟社会动态 | ⬜ |

### 第五部分：毕业设计

| 章节 | 标题 | 核心内容 | 状态 |
|------|------|----------|:----:|
| 第16章 | 毕业设计 | 构建属于你的完整多智能体应用 | ⬜ |

> 状态说明：⬜ 未开始 · 🔄 进行中 · ✅ 已完成

---

## 使用方式

1. 按章节顺序学习，阅读对应章节的在线文档
2. 在 `notes.md` 中记录重点知识和心得
3. 在 `code/` 目录下完成代码练习与实验
4. 完成第 1-15 章后，基于第 16 章完成毕业设计项目

## 环境要求

- Python 3.10+
- 推荐使用虚拟环境管理依赖（每章 `code/` 目录下可包含独立的 `requirements.txt`）
- 需要 LLM API Key（如 OpenAI、DeepSeek 等）的章节，请在 `code/` 目录下创建 `.env` 文件配置

## 参考资源

- [Hello Agents 在线文档](https://datawhalechina.github.io/hello-agents/)
- [Hello Agents GitHub](https://github.com/datawhalechina/hello-agents)
- [Datawhale 社区](https://datawhale.cn/)
