---
name: realtime-monitor
description: |
  中国A/H股实时行情监控与异动分析。监控个股和板块的实时行情、资金流向、
  北向资金、涨停跌停、龙虎榜等市场动态。
  触发关键词：实时行情、盯盘、市场监控、异动、涨停、跌停、北向资金、
  资金流向、龙虎榜、realtime、monitor
---

# 中国A/H股实时行情监控

## 概述
提供A股和H股的实时市场数据监控，覆盖个股行情、板块轮动、资金流向等维度。

## 数据获取方法

```python
import akshare as ak

# ========== 市场概览 ==========
# A股全市场实时行情
df_market = ak.stock_zh_a_spot_em()

# 大盘指数
df_index = ak.stock_zh_index_spot_em()  # 上证、深证、创业板等

# ========== 板块监控 ==========
# 行业板块实时行情
df_sector = ak.stock_board_industry_name_em()

# 概念板块实时行情
df_concept = ak.stock_board_concept_name_em()

# ========== 资金流向 ==========
# 个股资金流向
df_fund = ak.stock_individual_fund_flow(stock="代码", market="sh")

# 板块资金流向
df_sector_fund = ak.stock_sector_fund_flow_rank(indicator="今日")

# 北向资金实时
df_north = ak.stock_hsgt_north_net_flow_in_em(symbol="沪股通")

# ========== 涨跌停 ==========
# 涨停板
df_zt = ak.stock_zt_pool_em(date="20260317")

# 跌停板
df_dt = ak.stock_zt_pool_dtgc_em(date="20260317")

# 炸板（曾涨停后打开）
df_zb = ak.stock_zt_pool_zbgc_em(date="20260317")

# ========== 龙虎榜 ==========
df_lhb = ak.stock_lhb_detail_em(start_date="20260317", end_date="20260317")

# ========== 融资融券 ==========
df_margin = ak.stock_margin_sse(start_date="20260310", end_date="20260317")

# ========== 港股通 ==========
# 南向资金
df_south = ak.stock_hsgt_south_net_flow_in_em(symbol="港股通沪")
```

## 监控维度

### 1. 个股实时看板
- 最新价、涨跌幅、成交量、成交额
- 换手率、量比、委比
- 5档盘口（买1-5、卖1-5）
- 分时成交明细

### 2. 市场全景
- 三大指数走势（上证/深证/创业板）
- 涨跌家数统计
- 涨停/跌停数量
- 市场成交额（两市合计）
- 北向资金净流入

### 3. 板块热度
- 行业板块涨幅排行
- 概念板块涨幅排行
- 板块资金净流入排行
- 板块轮动分析

### 4. 资金监控
- 主力资金净流入Top20
- 北向资金个股增减持
- 融资余额变化
- 大宗交易数据

### 5. 异动预警
- 快速拉升/下跌（5分钟涨跌超3%）
- 放量异动（成交量突增）
- 涨停板封板/炸板
- 龙虎榜席位（机构/游资）

## 输出格式
- 表格形式展示关键数据
- 标注异动股票及原因
- 资金流向用↑↓箭头标注方向
- 重要数据加粗显示
