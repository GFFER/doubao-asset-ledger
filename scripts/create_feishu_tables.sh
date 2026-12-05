#!/usr/bin/env bash
# 在飞书端搭建「豆包资产台账」两张表结构（基于 schema.json）。
# 用法：bash create_feishu_tables.sh
# 依赖：lark-cli（已认证，user 身份）

set -euo pipefail

export PATH="$(npm prefix -g)/bin:$PATH"

SCHEMA_DIR="$(cd "$(dirname "$0")/../schema" && pwd)"
SCHEMA_JSON="$SCHEMA_DIR/schema.json"

echo "=== 豆包资产台账 建表工具 ==="
echo "schema: $SCHEMA_JSON"
echo ""

# 检查 lark-cli
if ! command -v lark-cli >/dev/null 2>&1; then
  echo "错误：未找到 lark-cli，请先安装并认证"
  exit 1
fi

echo "=== 1. 创建多维表格 base ==="
# 用 lark-cli base 创建 base
BASE_RESULT=$(lark-cli base +base-create --name "豆包资产台账" --format json 2>&1)
echo "$BASE_RESULT"

echo ""
echo "=== 提示 ==="
echo "建表后需手动或用 lark-cli 添加字段。"
echo "字段定义见 schema/schema.json 与 schema/*.md。"
echo ""
echo "说明：lark-cli base 的字段创建命令请以 lark-cli base --help 为准。"
echo "本脚本提供 schema 与扫描数据，建表字段可用 lark-cli 或飞书界面完成。"
