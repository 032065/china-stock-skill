# CLAUDE.md - 中国A/H股分析技能

## 项目概述
本技能插件（china-stock-analysis）是基于 [anthropics/financial-services-plugins](https://github.com/anthropics/financial-services-plugins)
架构构建的中国A/H股市场分析工具，专为中国大陆资本市场量身定制。

## 核心特性
- **实时数据**：基于AKShare/Tushare等中国本土数据源，获取实时行情和财务数据
- **全市场覆盖**：支持沪市(SH)、深市(SZ)、港股(HK)三大交易所
- **深度分析**：可生成8000-15000字的机构级深度研究报告
- **中国特色指标**：北向资金、龙虎榜、涨停跌停、融资融券、AH比价等

## 技能列表
1. **deep-analysis** - 个股深度分析报告生成
2. **comps-analysis** - 可比公司估值对比
3. **financial-model** - 三表联动财务预测模型
4. **realtime-monitor** - 实时行情监控
5. **sector-analysis** - 行业深度研究
6. **valuation** - 多方法估值分析

## 命令列表
- `/china-stock:analyze <代码>` - 生成深度分析报告
- `/china-stock:comps <代码/行业>` - 可比公司分析
- `/china-stock:monitor [代码]` - 实时行情监控
- `/china-stock:valuation <代码>` - 估值分析
- `/china-stock:sector <行业>` - 行业研究
- `/china-stock:model <代码>` - 财务建模

## 数据源配置
在 `.mcp.json` 中配置了以下数据源：
- **AKShare**：开源免费，是主要数据源
- **Tushare Pro**：需注册token（设置环境变量 TUSHARE_TOKEN）
- **东方财富**：实时行情和资金流向
- **巨潮资讯**：监管披露和公告
- **新浪财经**：实时行情推送

## 使用前提
```bash
# 安装Python依赖
pip install akshare pandas openpyxl tushare
```
