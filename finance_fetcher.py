import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional


def get_stock_indices() -> list[dict]:
    results = []
    indices = {
        "上证指数": "sh000001",
        "深证成指": "sz399001",
        "创业板指": "sz399006",
        "沪深300": "sh000300",
    }
    for name, code in indices.items():
        try:
            df = ak.stock_zh_index_daily(symbol=code)
            if df is not None and not df.empty:
                latest = df.iloc[-1]
                prev = df.iloc[-2] if len(df) > 1 else latest
                close = float(latest["close"])
                prev_close = float(prev["close"])
                change = close - prev_close
                change_pct = (change / prev_close) * 100
                results.append({
                    "name": name,
                    "code": code,
                    "close": round(close, 2),
                    "change": round(change, 2),
                    "change_pct": round(change_pct, 2),
                    "date": str(latest["date"]) if "date" in df.columns else "",
                })
        except Exception:
            pass
    return results


def get_global_indices() -> list[dict]:
    results = []
    global_index_map = {
        "道琼斯": ".DJI",
        "纳斯达克": ".IXIC",
        "标普500": ".INX",
    }
    for name, symbol in global_index_map.items():
        try:
            df = ak.index_us_stock_sina(symbol=symbol)
            if df is not None and not df.empty and len(df) >= 2:
                latest = df.iloc[-1]
                prev = df.iloc[-2]
                close = float(latest["close"])
                prev_close = float(prev["close"])
                change = close - prev_close
                change_pct = (change / prev_close) * 100
                results.append({
                    "name": name,
                    "close": round(close, 2),
                    "change": round(change, 2),
                    "change_pct": round(change_pct, 2),
                })
        except Exception:
            pass

    try:
        df = ak.stock_hk_index_daily_sina(symbol="HSI")
        if df is not None and not df.empty and len(df) >= 2:
            latest = df.iloc[-1]
            prev = df.iloc[-2]
            close = float(latest["close"])
            prev_close = float(prev["close"])
            change = close - prev_close
            change_pct = (change / prev_close) * 100
            results.append({
                "name": "恒生指数",
                "close": round(close, 2),
                "change": round(change, 2),
                "change_pct": round(change_pct, 2),
            })
    except Exception:
        pass

    try:
        df = ak.index_us_stock_sina(symbol=".N225")
        if df is not None and not df.empty and len(df) >= 2:
            latest = df.iloc[-1]
            prev = df.iloc[-2]
            close = float(latest["close"])
            prev_close = float(prev["close"])
            change = close - prev_close
            change_pct = (change / prev_close) * 100
            results.append({
                "name": "日经225",
                "close": round(close, 2),
                "change": round(change, 2),
                "change_pct": round(change_pct, 2),
            })
    except Exception:
        pass

    return results


def get_market_news() -> list[dict]:
    news_list = []
    try:
        df = ak.stock_news_em(symbol="财经")
        if df is not None and not df.empty:
            for _, row in df.head(15).iterrows():
                news_list.append({
                    "title": str(row.get("新闻标题", "")),
                    "content": str(row.get("新闻内容", "")),
                    "source": str(row.get("文章来源", "")),
                    "time": str(row.get("发布时间", "")),
                })
    except Exception:
        pass

    if not news_list:
        try:
            df = ak.news_cctv(date=(datetime.now() - timedelta(days=1)).strftime("%Y%m%d"))
            if df is not None and not df.empty:
                for _, row in df.head(15).iterrows():
                    news_list.append({
                        "title": str(row.get("title", "")),
                        "content": str(row.get("content", "")),
                        "source": "央视新闻",
                        "time": str(row.get("date", "")),
                    })
        except Exception:
            pass

    if not news_list:
        try:
            df = ak.news_economic_baidu(symbol="财经")
            if df is not None and not df.empty:
                for _, row in df.head(15).iterrows():
                    news_list.append({
                        "title": str(row.get("title", "")),
                        "content": str(row.get("abstract", "")),
                        "source": str(row.get("source", "")),
                        "time": str(row.get("time", "")),
                    })
        except Exception:
            pass

    return news_list


def get_hot_sectors() -> list[dict]:
    results = []
    try:
        df = ak.stock_board_concept_name_em()
        if df is not None and not df.empty:
            df_sorted = df.sort_values(by="涨跌幅", ascending=False)
            for _, row in df_sorted.head(10).iterrows():
                results.append({
                    "name": str(row["板块名称"]),
                    "change_pct": round(float(row["涨跌幅"]), 2),
                    "up_count": int(row["上涨家数"]) if pd.notna(row.get("上涨家数")) else 0,
                    "down_count": int(row["下跌家数"]) if pd.notna(row.get("下跌家数")) else 0,
                })
    except Exception:
        pass

    if not results:
        try:
            df = ak.stock_board_industry_name_em()
            if df is not None and not df.empty:
                df_sorted = df.sort_values(by="涨跌幅", ascending=False)
                for _, row in df_sorted.head(10).iterrows():
                    results.append({
                        "name": str(row["板块名称"]),
                        "change_pct": round(float(row["涨跌幅"]), 2),
                        "up_count": int(row["上涨家数"]) if pd.notna(row.get("上涨家数")) else 0,
                        "down_count": int(row["下跌家数"]) if pd.notna(row.get("下跌家数")) else 0,
                    })
        except Exception:
            pass

    if not results:
        try:
            df = ak.stock_sector_fund_flow_rank(indicator="今日", sector_type="概念资金流")
            if df is not None and not df.empty:
                for _, row in df.head(10).iterrows():
                    name = str(row.get("名称", row.get("板块", "")))
                    change_pct = float(row.get("涨跌幅", 0))
                    results.append({
                        "name": name,
                        "change_pct": round(change_pct, 2),
                        "up_count": 0,
                        "down_count": 0,
                    })
        except Exception:
            pass

    return results


def get_finance_data() -> dict:
    cn_indices = get_stock_indices()
    global_indices = get_global_indices()
    news = get_market_news()
    sectors = get_hot_sectors()
    today = datetime.now().strftime("%Y年%m月%d日")
    return {
        "date": today,
        "cn_indices": cn_indices,
        "global_indices": global_indices,
        "news": news,
        "sectors": sectors,
    }
