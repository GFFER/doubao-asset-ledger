# doubao-asset-ledger

> 豆包桌面客户端资产台账搭建器 —— 把豆包现有 Skill/工作台/MCP/经验，装进一套结构化台账表，后续一个个配置。

[![License](https://img.shields.io/badge/license-CC%20BY-NC-SA%204.0-blue.svg)](LICENSE)

## 这是什么

豆包的 skill、工作台、MCP 链接器、经验，分散在客户端本地目录里，难以统一盘点、评分、复用。本项目把它们抽象成**两张结构化台账表**，并内置完整表结构（字段名/类型/选项/备注），让你在任何飞书端或本地一键搭建同款表、扫描豆包资产装入、后续逐个配置。

## 两张表

| 表 | 字段数 | 用途 |
|---|---|---|
| 工具资产总账 | 44 | 资产的标识、分类、描述、元数据、评分、热度、归档状态 |
| 资产深度分析 | 17 | 资产的场景、能力上限、Bug 风险、改进建议、用户评价 |

表结构权威定义见 [`schema/schema.json`](schema/schema.json)，人读版见 [`schema/`](schema/) 目录下的 md 文件（含每个字段的备注）。

## 快速开始

### 1. 扫描豆包现有资产

```bash
python3 scripts/scan_doubao_skills.py
# 输出 examples/doubao_assets.json
```

### 2. 搭建表结构

- **飞书端**：参照 [`schema/schema.json`](schema/schema.json) 用 `lark-cli base` 建两张表，字段逐个添加。
- **本地**：直接用 schema 定义建 SQLite/CSV 表。

### 3. 装入数据、逐个配置

扫描结果写入表 1，再逐个补充「适用场景/依赖链接器/价值分/质量评级」等完成深度配置。

## 目录结构

```
doubao-asset-ledger/
├── SKILL.md                      # Skill 主文件（AI 读这个）
├── schema/
│   ├── schema.json               # 机器可读 schema（权威）
│   ├── table1-工具资产总账.md     # 表1 结构+备注
│   └── table2-资产深度分析.md     # 表2 结构+备注
├── scripts/
│   ├── scan_doubao_skills.py     # 扫描豆包 skill 资产
│   └── create_feishu_tables.sh   # 飞书建表引导
└── examples/
    └── doubao_assets.json        # 扫描结果样例
```

## 关键约定

- **资产ID = 技能目录名**，全局唯一，去重、回填链接以此为准。
- **豆包无热度接口**：热度字段固定「未知/0」，代表「无数据」而非「没人用」。
- **价值分算法**：能力密度30 + 描述完整20 + 子目录15 + 官方背景20 + 维护新鲜15。

## 许可

本项目采用 [CC BY-NC-SA 4.0](LICENSE) —— **署名、非商业使用、相同方式共享**。仅供个人自用与学习研究，不可商用。

> 说明：表结构源自豆包桌面客户端的资产组织方式，本项目只提供「表结构模板 + 扫描工具」，不包含豆包任何私有数据或凭证。
