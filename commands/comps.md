# /china-stock:comps

构建可比公司估值分析表。

## 用法
```
/china-stock:comps <股票代码或行业名称>
```

## 参数
- `股票代码`：以该公司所在行业自动筛选可比公司
- `行业名称`：直接指定申万行业分类

## 示例
```
/china-stock:comps 000001
/china-stock:comps 银行
/china-stock:comps 光伏设备
```

## 输出
- 可比公司估值对比表（PE/PB/PS/EV/EBITDA）
- 经营指标对比（营收增速/毛利率/净利率/ROE）
- 统计汇总（中位数/分位数）
- 目标公司溢价/折价分析
