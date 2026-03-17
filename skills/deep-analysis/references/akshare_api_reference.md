# AKShare API 常用接口速查表

## A股行情
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_zh_a_spot_em()` | A股全市场实时行情 | 无 |
| `stock_individual_info_em(symbol)` | 个股基本信息 | symbol: 股票代码 |
| `stock_zh_a_hist(symbol, period, start_date, end_date, adjust)` | A股历史K线 | adjust: qfq/hfq/"" |
| `stock_zh_a_minute(symbol, period)` | A股分钟级数据 | period: 1/5/15/30/60 |

## H股行情
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_hk_spot_em()` | 港股全市场实时行情 | 无 |
| `stock_hk_hist(symbol, period, start_date, end_date, adjust)` | 港股历史K线 | |
| `stock_zh_ah_spot()` | AH股比价 | 无 |

## 财务数据
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_financial_report_sina(stock, symbol)` | 三大财务报表 | symbol: 利润表/资产负债表/现金流量表 |
| `stock_financial_analysis_indicator(symbol)` | 主要财务指标 | symbol: 股票代码 |

## 估值数据
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_a_indicator_lg(symbol)` | PE/PB/PS历史数据 | symbol: 股票代码 |

## 资金流向
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_individual_fund_flow(stock, market)` | 个股资金流向 | market: sh/sz |
| `stock_hsgt_north_net_flow_in_em(symbol)` | 北向资金 | symbol: 沪股通/深股通 |
| `stock_hsgt_south_net_flow_in_em(symbol)` | 南向资金 | symbol: 港股通沪/港股通深 |
| `stock_sector_fund_flow_rank(indicator)` | 板块资金流向 | indicator: 今日/5日/10日 |

## 市场特色数据
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_zt_pool_em(date)` | 涨停池 | date: YYYYMMDD |
| `stock_zt_pool_dtgc_em(date)` | 跌停池 | date: YYYYMMDD |
| `stock_lhb_detail_em(start_date, end_date)` | 龙虎榜明细 | |
| `stock_main_stock_holder(stock)` | 十大股东 | stock: 股票代码 |
| `stock_institute_hold(symbol)` | 机构持仓 | symbol: 报告期如20253 |

## 行业板块
| 函数 | 说明 | 参数 |
|------|------|------|
| `stock_board_industry_name_em()` | 行业板块列表 | 无 |
| `stock_board_industry_cons_em(symbol)` | 行业成分股 | symbol: 行业名称 |
| `stock_board_concept_name_em()` | 概念板块列表 | 无 |
| `stock_board_industry_hist_em(symbol, ...)` | 行业指数K线 | |

## 宏观数据
| 函数 | 说明 |
|------|------|
| `macro_china_gdp()` | GDP数据 |
| `macro_china_cpi_monthly()` | CPI月度数据 |
| `macro_china_pmi()` | PMI数据 |
| `bond_zh_us_rate(start_date)` | 中美国债收益率 |

## 融资融券
| 函数 | 说明 |
|------|------|
| `stock_margin_sse(start_date, end_date)` | 沪市融资融券汇总 |
| `stock_margin_detail_szse(date)` | 深市融资融券明细 |

## 指数数据
| 函数 | 说明 | 常用代码 |
|------|------|---------|
| `stock_zh_index_spot_em()` | 指数实时行情 | |
| `stock_zh_index_daily(symbol)` | 指数日线 | sh000001(上证)/sz399001(深证)/sz399006(创业板) |
