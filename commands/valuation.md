# /china-stock:valuation

对个股进行多方法估值分析，计算目标价。

## 用法
```
/china-stock:valuation <股票代码> [估值方法]
```

## 参数
- `股票代码`：目标股票代码
- `估值方法`（可选）：dcf / pe / pb / ps / ebitda / ddm / all（默认all）

## 示例
```
/china-stock:valuation 600519
/china-stock:valuation 000001 pb
/china-stock:valuation 00700 dcf
```

## 输出
- 各估值方法详细计算过程
- 敏感性分析表
- 估值汇总与加权目标价
- 投资评级
