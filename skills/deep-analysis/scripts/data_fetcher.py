#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中国A/H股数据获取工具
基于AKShare开源库，提供实时行情、财务报表、估值数据等
安装依赖: pip install akshare pandas openpyxl
"""

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')


class ChinaStockDataFetcher:
    """中国A/H股数据获取器"""

    def __init__(self):
        self.today = datetime.now().strftime('%Y%m%d')
        self.year_ago = (datetime.now() - timedelta(days=365)).strftime('%Y%m%d')
        self.three_years_ago = (datetime.now() - timedelta(days=365*3)).strftime('%Y%m%d')

    # ==================== 实时行情 ====================

    def get_realtime_quote(self, symbol: str) -> dict:
        """获取A股实时行情"""
        try:
            df = ak.stock_individual_info_em(symbol=symbol)
            info = dict(zip(df['item'], df['value']))
            return {"status": "success", "data": info}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def get_realtime_quote_detail(self, symbol: str) -> dict:
        """获取A股实时详细行情（含盘口）"""
        try:
            df = ak.stock_zh_a_spot_em()
            row = df[df['代码'] == symbol]
            if row.empty:
                return {"status": "error", "message": f"未找到股票 {symbol}"}
            return {"status": "success", "data": row.iloc[0].to_dict()}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def get_hk_realtime_quote(self, symbol: str) -> dict:
        """获取港股实时行情"""
        try:
            df = ak.stock_hk_spot_em()
            row = df[df['代码'] == symbol]
            if row.empty:
                return {"status": "error", "message": f"未找到港股 {symbol}"}
            return {"status": "success", "data": row.iloc[0].to_dict()}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    # ==================== 历史K线 ====================

    def get_daily_kline(self, symbol: str, start_date: str = None,
                        end_date: str = None, adjust: str = "qfq") -> pd.DataFrame:
        """获取A股日K线数据"""
        start = start_date or self.three_years_ago
        end = end_date or self.today
        try:
            df = ak.stock_zh_a_hist(
                symbol=symbol, period="daily",
                start_date=start, end_date=end, adjust=adjust
            )
            return df
        except Exception as e:
            print(f"获取K线失败: {e}")
            return pd.DataFrame()

    def get_hk_daily_kline(self, symbol: str, start_date: str = None,
                           end_date: str = None) -> pd.DataFrame:
        """获取港股日K线数据"""
        start = start_date or self.three_years_ago
        end = end_date or self.today
        try:
            df = ak.stock_hk_hist(
                symbol=symbol, period="daily",
                start_date=start, end_date=end, adjust="qfq"
            )
            return df
        except Exception as e:
            print(f"获取港股K线失败: {e}")
            return pd.DataFrame()

    # ==================== 财务报表 ====================

    def get_financial_statements(self, symbol: str) -> dict:
        """获取三大财务报表"""
        result = {}
        for report_type in ["利润表", "资产负债表", "现金流量表"]:
            try:
                df = ak.stock_financial_report_sina(stock=symbol, symbol=report_type)
                result[report_type] = df
            except Exception as e:
                result[report_type] = f"获取失败: {e}"
        return result

    def get_financial_indicators(self, symbol: str) -> pd.DataFrame:
        """获取主要财务指标"""
        try:
            df = ak.stock_financial_analysis_indicator(symbol=symbol)
            return df
        except Exception as e:
            print(f"获取财务指标失败: {e}")
            return pd.DataFrame()

    # ==================== 估值数据 ====================

    def get_valuation_history(self, symbol: str) -> pd.DataFrame:
        """获取历史PE/PB/PS数据"""
        try:
            df = ak.stock_a_indicator_lg(symbol=symbol)
            return df
        except Exception as e:
            print(f"获取估值数据失败: {e}")
            return pd.DataFrame()

    # ==================== 资金流向 ====================

    def get_fund_flow(self, symbol: str, market: str = "sh") -> pd.DataFrame:
        """获取个股资金流向"""
        try:
            df = ak.stock_individual_fund_flow(stock=symbol, market=market)
            return df
        except Exception as e:
            print(f"获取资金流向失败: {e}")
            return pd.DataFrame()

    def get_north_flow(self, symbol: str = "沪股通") -> pd.DataFrame:
        """获取北向资金流向"""
        try:
            df = ak.stock_hsgt_north_net_flow_in_em(symbol=symbol)
            return df
        except Exception as e:
            print(f"获取北向资金失败: {e}")
            return pd.DataFrame()

    # ==================== 股东信息 ====================

    def get_top_holders(self, symbol: str) -> pd.DataFrame:
        """获取十大股东"""
        try:
            df = ak.stock_main_stock_holder(stock=symbol)
            return df
        except Exception as e:
            print(f"获取股东信息失败: {e}")
            return pd.DataFrame()

    # ==================== 行业数据 ====================

    def get_industry_list(self) -> pd.DataFrame:
        """获取申万行业分类列表"""
        try:
            df = ak.stock_board_industry_name_em()
            return df
        except Exception as e:
            print(f"获取行业列表失败: {e}")
            return pd.DataFrame()

    def get_industry_stocks(self, industry: str) -> pd.DataFrame:
        """获取行业成分股"""
        try:
            df = ak.stock_board_industry_cons_em(symbol=industry)
            return df
        except Exception as e:
            print(f"获取行业成分股失败: {e}")
            return pd.DataFrame()

    # ==================== 龙虎榜 ====================

    def get_billboard(self, start_date: str = None, end_date: str = None) -> pd.DataFrame:
        """获取龙虎榜数据"""
        start = start_date or (datetime.now() - timedelta(days=7)).strftime('%Y%m%d')
        end = end_date or self.today
        try:
            df = ak.stock_lhb_detail_em(start_date=start, end_date=end)
            return df
        except Exception as e:
            print(f"获取龙虎榜失败: {e}")
            return pd.DataFrame()

    # ==================== 融资融券 ====================

    def get_margin_data(self, symbol: str) -> pd.DataFrame:
        """获取个股融资融券数据"""
        try:
            df = ak.stock_margin_detail_szse(date=self.today)
            if symbol:
                df = df[df['证券代码'] == symbol]
            return df
        except Exception as e:
            print(f"获取融资融券数据失败: {e}")
            return pd.DataFrame()

    # ==================== AH比价 ====================

    def get_ah_comparison(self) -> pd.DataFrame:
        """获取AH股比价数据"""
        try:
            df = ak.stock_zh_ah_spot()
            return df
        except Exception as e:
            print(f"获取AH比价失败: {e}")
            return pd.DataFrame()

    # ==================== 宏观数据 ====================

    def get_gdp_data(self) -> pd.DataFrame:
        """获取GDP数据"""
        try:
            df = ak.macro_china_gdp()
            return df
        except Exception as e:
            print(f"获取GDP数据失败: {e}")
            return pd.DataFrame()

    def get_cpi_data(self) -> pd.DataFrame:
        """获取CPI数据"""
        try:
            df = ak.macro_china_cpi_monthly()
            return df
        except Exception as e:
            print(f"获取CPI数据失败: {e}")
            return pd.DataFrame()

    def get_pmi_data(self) -> pd.DataFrame:
        """获取PMI数据"""
        try:
            df = ak.macro_china_pmi()
            return df
        except Exception as e:
            print(f"获取PMI数据失败: {e}")
            return pd.DataFrame()

    # ==================== 综合报告数据包 ====================

    def get_full_data_pack(self, symbol: str, market: str = "a") -> dict:
        """
        获取完整的分析数据包
        Args:
            symbol: 股票代码 (如 "000001" 或 "00700")
            market: "a" 表示A股, "hk" 表示港股
        Returns:
            包含所有分析所需数据的字典
        """
        print(f"正在获取 {symbol} 的完整数据包...")
        data_pack = {
            "symbol": symbol,
            "market": market,
            "fetch_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        }

        # 1. 实时行情
        print("  [1/8] 获取实时行情...")
        if market == "a":
            data_pack["realtime"] = self.get_realtime_quote(symbol)
            data_pack["realtime_detail"] = self.get_realtime_quote_detail(symbol)
        else:
            data_pack["realtime"] = self.get_hk_realtime_quote(symbol)

        # 2. 历史K线
        print("  [2/8] 获取历史K线...")
        if market == "a":
            data_pack["daily_kline"] = self.get_daily_kline(symbol)
        else:
            data_pack["daily_kline"] = self.get_hk_daily_kline(symbol)

        # 3. 财务报表
        print("  [3/8] 获取财务报表...")
        if market == "a":
            data_pack["financial_statements"] = self.get_financial_statements(symbol)
            data_pack["financial_indicators"] = self.get_financial_indicators(symbol)

        # 4. 估值数据
        print("  [4/8] 获取估值数据...")
        if market == "a":
            data_pack["valuation"] = self.get_valuation_history(symbol)

        # 5. 资金流向
        print("  [5/8] 获取资金流向...")
        if market == "a":
            mkt = "sh" if symbol.startswith("6") else "sz"
            data_pack["fund_flow"] = self.get_fund_flow(symbol, mkt)

        # 6. 北向资金
        print("  [6/8] 获取北向资金...")
        if market == "a":
            direction = "沪股通" if symbol.startswith("6") else "深股通"
            data_pack["north_flow"] = self.get_north_flow(direction)

        # 7. 股东信息
        print("  [7/8] 获取股东信息...")
        if market == "a":
            data_pack["holders"] = self.get_top_holders(symbol)

        # 8. AH比价（如果是双重上市）
        print("  [8/8] 获取AH比价...")
        data_pack["ah_comparison"] = self.get_ah_comparison()

        print(f"数据包获取完成！共 {len(data_pack)} 个数据模块")
        return data_pack


def export_to_excel(data_pack: dict, output_path: str):
    """将数据包导出为Excel文件"""
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for key, value in data_pack.items():
            if isinstance(value, pd.DataFrame) and not value.empty:
                sheet_name = key[:31]  # Excel sheet名最长31字符
                value.to_excel(writer, sheet_name=sheet_name, index=False)
    print(f"数据已导出至: {output_path}")


# ==================== 使用示例 ====================
if __name__ == "__main__":
    fetcher = ChinaStockDataFetcher()

    # 示例：获取平安银行完整数据包
    # data = fetcher.get_full_data_pack("000001", market="a")

    # 示例：获取腾讯港股数据
    # data = fetcher.get_full_data_pack("00700", market="hk")

    # 示例：导出数据到Excel
    # export_to_excel(data, "平安银行_数据包.xlsx")

    print("数据获取工具已就绪，请调用相应方法获取数据。")
    print("示例: fetcher.get_realtime_quote('000001')")
