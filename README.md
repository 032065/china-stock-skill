# 中国A/H股深度分析技能（China Stock Analysis Skill）

## 📋 使用说明书

---

## 一、项目简介

本技能插件基于 GitHub 上 Anthropic 官方开源的 [financial-services-plugins](https://github.com/anthropics/financial-services-plugins) 架构构建，针对**中国A股和H股市场**进行了全面本土化适配。

### 核心亮点

| 特性 | 说明 |
|------|------|
| 实时数据 | 基于AKShare等中国本土开源数据接口，实时获取行情和财务数据 |
| 市场覆盖 | 沪市(SH) + 深市(SZ) + 港股(HK) 三大交易所全覆盖 |
| 深度报告 | 可生成8000-15000字的卖方研究所级别深度研报 |
| 中国特色 | 北向资金、龙虎榜、涨跌停、融资融券、AH比价等特色指标 |
| 多种估值 | DCF/PE/PB/PS/EV-EBITDA/DDM/NAV 七种估值方法 |
| 行业覆盖 | 银行、新能源、半导体、消费、医药、地产等行业专属模板 |

---

## 二、目录结构

```
china-stock-skill/
├── .claude-plugin/
│   └── plugin.json              # 插件清单（名称、版本、描述）
├── .mcp.json                    # MCP数据源配置（AKShare/Tushare/东方财富等）
├── CLAUDE.md                    # Claude项目说明
├── commands/                    # 斜杠命令
│   ├── analyze.md               # /china-stock:analyze - 深度分析
│   ├── comps.md                 # /china-stock:comps - 可比公司
│   ├── model.md                 # /china-stock:model - 财务建模
│   ├── monitor.md               # /china-stock:monitor - 实时监控
│   ├── sector.md                # /china-stock:sector - 行业研究
│   └── valuation.md             # /china-stock:valuation - 估值分析
├── skills/                      # 技能定义
│   ├── deep-analysis/           # 深度分析报告
│   │   ├── SKILL.md             # 技能主文件（报告结构、工作流程）
│   │   ├── references/
│   │   │   └── akshare_api_reference.md  # AKShare API速查表
│   │   └── scripts/
│   │       └── data_fetcher.py  # Python数据获取工具类
│   ├── comps-analysis/
│   │   └── SKILL.md             # 可比公司分析
│   ├── financial-model/
│   │   └── SKILL.md             # 三表联动财务模型
│   ├── realtime-monitor/
│   │   └── SKILL.md             # 实时行情监控
│   ├── sector-analysis/
│   │   └── SKILL.md             # 行业深度研究
│   └── valuation/
│       └── SKILL.md             # 多方法估值分析
└── README（本文件）.md
```

---

## 三、安装与配置

### 3.1 前置依赖

```bash
# 安装Python数据获取库（必需）
pip install akshare pandas openpyxl

# 可选：安装Tushare（需要注册获取token）
pip install tushare
# 注册地址: https://tushare.pro/register
```

### 3.2 安装技能到Claude

**方法一：Claude Cowork（推荐）**
1. 打开 Claude Cowork
2. 点击 "+" 添加插件
3. 选择"本地文件夹"，定位到桌面的 `china-stock-skill` 文件夹
4. 安装完成后即可使用

**方法二：Claude Code**
1. 将 `china-stock-skill` 文件夹放到项目根目录
2. Claude Code 会自动识别 `.claude-plugin/plugin.json` 并加载技能
3. 在对话中直接使用命令或触发关键词

### 3.3 配置Tushare Token（可选）

如果使用Tushare数据源，设置环境变量：
```bash
# Windows
set TUSHARE_TOKEN=你的token

# Linux/Mac
export TUSHARE_TOKEN=你的token
```

---

## 四、功能详解

### 4.1 深度分析报告（/china-stock:analyze）

**触发方式：**
- 命令：`/china-stock:analyze 600519`
- 自然语言：「帮我深度分析一下贵州茅台」「生成一份平安银行的研究报告」

**报告内容（7大章节）：**
1. **投资摘要** - 评级、目标价、核心逻辑、关键预测表
2. **公司概况** - 发展历程、股权结构、管理层、业务构成、核心竞争力
3. **行业分析** - 市场规模、产业链、竞争格局、政策环境
4. **财务分析** - 盈利能力、成长性、运营效率、偿债能力、现金流、杜邦分解
5. **估值分析** - DCF + PE + PB + 可比公司多方法估值
6. **催化剂与风险** - 上行催化剂、下行风险、三情景分析
7. **投资建议** - 综合评级、买入区间、持有期限

**报告长度：** 8,000 - 15,000字

### 4.2 可比公司分析（/china-stock:comps）

**触发方式：**
- 命令：`/china-stock:comps 000001` 或 `/china-stock:comps 银行`
- 自然语言：「平安银行和同行业公司的估值对比」

**输出内容：**
- 5-10家可比公司的估值倍数对比（PE/PB/PS/EV/EBITDA）
- 经营指标对比（营收增速/毛利率/净利率/ROE）
- 统计汇总（最大/75分位/中位数/25分位/最小）
- 目标公司在同行中的定位（溢价/折价分析）

### 4.3 实时行情监控（/china-stock:monitor）

**触发方式：**
- 命令：`/china-stock:monitor` （全市场概览）
- 命令：`/china-stock:monitor 000001` （个股详情）
- 自然语言：「今天市场行情怎么样」「看一下北向资金」

**监控维度：**
- 三大指数实时走势
- 涨跌家数、涨停跌停统计
- 北向/南向资金实时流向
- 板块轮动和资金流向排行
- 龙虎榜席位分析

### 4.4 估值分析（/china-stock:valuation）

**触发方式：**
- 命令：`/china-stock:valuation 600519`
- 自然语言：「帮我给茅台做个DCF估值」

**估值方法：**
| 方法 | 适用场景 |
|------|---------|
| DCF自由现金流折现 | 通用，尤其适合稳定盈利企业 |
| PE市盈率 | 通用 |
| PB市净率 | 银行、保险、地产等重资产行业 |
| PS市销率 | 高增长/亏损企业（互联网、创新药） |
| EV/EBITDA | 资本密集型行业、跨境对比 |
| DDM股息折现 | 高分红蓝筹（银行、电力、高速公路） |
| NAV资产重估 | 地产、矿业 |

### 4.5 行业研究（/china-stock:sector）

**触发方式：**
- 命令：`/china-stock:sector 光伏设备`
- 自然语言：「分析一下半导体行业」

**报告内容：**
- 行业概况与市场规模
- 产业链上中下游分析
- 竞争格局（CR3/CR5/HHI）
- 政策环境与监管动态
- 行业内公司财务对比
- 投资策略与推荐标的

### 4.6 财务建模（/china-stock:model）

**触发方式：**
- 命令：`/china-stock:model 600519`
- 自然语言：「帮我建一个茅台的财务模型」

**输出：**
- Excel格式三表联动模型
- 假设页（收入增速、毛利率、费用率等可调参数）
- 利润表、资产负债表、现金流量表预测（3-5年）
- 关键指标汇总（ROE/ROIC/FCF等）
- 所有单元格使用公式链接，非硬编码数值

---

## 五、数据源说明

### 主要数据源：AKShare（推荐）

| 项目 | 说明 |
|------|------|
| 官网 | https://akshare.akfamily.xyz/ |
| 安装 | `pip install akshare` |
| 费用 | 完全免费、开源 |
| 数据范围 | A股/H股行情、财务报表、资金流向、宏观数据等 |
| 更新频率 | 实时（交易时段） |
| 优势 | 无需注册、接口丰富、社区活跃 |

### 辅助数据源：Tushare Pro

| 项目 | 说明 |
|------|------|
| 官网 | https://tushare.pro/ |
| 安装 | `pip install tushare` |
| 费用 | 基础免费，高级功能需积分 |
| 注册 | 需要注册账号获取API Token |
| 优势 | 数据质量高、字段规范 |

### 数据获取示例

```python
import akshare as ak

# 获取贵州茅台实时行情
info = ak.stock_individual_info_em(symbol="600519")
print(info)

# 获取最近1年日K线
kline = ak.stock_zh_a_hist(
    symbol="600519", period="daily",
    start_date="20250317", end_date="20260317",
    adjust="qfq"
)
print(kline.tail())

# 获取财务指标
fin = ak.stock_financial_analysis_indicator(symbol="600519")
print(fin.head())

# 获取北向资金
north = ak.stock_hsgt_north_net_flow_in_em(symbol="沪股通")
print(north.tail())
```

---

## 六、中国市场特色功能

### 6.1 北向资金追踪
外资通过沪深港通流入A股的资金被称为"北向资金"，被市场视为"聪明钱"的重要参考。
- 实时监控北向资金净流入/流出
- 个股级别的北向资金持仓变动
- 与大盘走势的相关性分析

### 6.2 龙虎榜分析
当个股出现异常波动（如涨停/跌停）时，交易所会公布买卖前五席位。
- 机构席位买卖分析
- 知名游资席位追踪
- 席位历史胜率统计

### 6.3 涨跌停分析
A股实行10%/20%涨跌幅限制（创业板/科创板20%，北交所30%）。
- 涨停板数量与连板股统计
- 炸板率分析
- 跌停个股原因分析

### 6.4 融资融券数据
- 融资余额变化趋势（反映杠杆资金情绪）
- 融券余额变化（反映空头力量）
- 个股融资买入额排行

### 6.5 AH比价
对于同时在A股和H股上市的公司，分析A/H溢价率变化趋势和套利机会。

---

## 七、与原版插件的对比

| 特性 | 原版(financial-services-plugins) | 中国版(china-stock-skill) |
|------|------|------|
| 目标市场 | 美股/全球 | 中国A股/H股 |
| 数据源 | FactSet/Bloomberg/S&P | AKShare/Tushare/东方财富 |
| 会计准则 | US GAAP/IFRS | 中国企业会计准则(CAS) |
| 估值参数 | 美国国债/美股ERP | 中国国债/A股ERP |
| 特色指标 | - | 北向资金/龙虎榜/涨跌停/融资融券 |
| 行业分类 | GICS | 申万行业分类 |
| 语言 | 英文 | 中文 |
| 数据成本 | 需要付费数据订阅 | AKShare完全免费 |
| 报告风格 | 欧美投行风格 | 中国卖方研究所风格 |

---

## 八、常见问题

**Q1: AKShare安装报错怎么办？**
```bash
# 升级pip后重试
pip install --upgrade pip
pip install akshare --upgrade
```

**Q2: 数据获取返回空值？**
- 检查股票代码是否正确（A股6位纯数字，H股5位）
- 确认是否在交易时间获取实时数据
- 部分历史数据可能需要等待AKShare更新

**Q3: 如何获取更高频的数据？**
- AKShare支持1/5/15/30/60分钟级别数据
- 使用 `stock_zh_a_minute(symbol, period)` 获取分钟数据

**Q4: 港股数据获取失败？**
- 港股代码使用5位，如腾讯为 "00700"
- 港股实时数据可能有15分钟延迟

**Q5: 如何自定义报告模板？**
- 直接编辑 `skills/deep-analysis/SKILL.md` 中的"报告结构"部分
- 修改后立即生效，无需重启

---

## 九、开发与扩展

### 添加新技能
1. 在 `skills/` 下创建新目录
2. 创建 `SKILL.md` 文件，遵循YAML frontmatter格式
3. 可选：添加 `references/` 和 `scripts/` 子目录

### 添加新命令
1. 在 `commands/` 下创建新的 `.md` 文件
2. 按照现有命令格式编写用法说明

### 自定义数据源
编辑 `.mcp.json` 文件，添加或修改MCP服务器配置。

---

## 十、免责声明

本工具仅供学习和研究使用，不构成任何投资建议。股市有风险，投资需谨慎。
所有分析结论基于公开数据和模型计算，可能存在偏差。投资决策请以自身判断为准，
并咨询专业投资顾问。

---

*构建日期: 2026-03-17*
*基于: [anthropics/financial-services-plugins](https://github.com/anthropics/financial-services-plugins)*
*数据源: AKShare (https://akshare.akfamily.xyz/)*
