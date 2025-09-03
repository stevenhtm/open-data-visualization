# -*- coding: utf-8 -*-
"""
Created on Sep. 2025

@author: Steven Lin
"""

# fetch_data.py
import requests
import os
import json
from datetime import date, timedelta

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_PATH = os.path.join(BASE_DIR, "data", "air_quality_raw.json")

def fetch_air_quality_json():
    """
    下載過去 6 個月的空氣品質 JSON，存到 data/air_quality_raw.json
    如果下載失敗，使用已存在的本地檔案
    """
    os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)

    # 計算日期範圍（6 個月前 ~ 今天）
    today = date.today()
    six_months_ago = today - timedelta(days=180)

    # 正確 OData API URL
    url = (
        "https://data.moenv.gov.tw/api/v2/aqx_p_488"
        "?api_key=58d6040c-dca7-407f-a244-d0bfdfa8144a"
        f"&$filter=datacreationdate ge {six_months_ago}"
        "&$format=JSON"
        "&$limit=100000"
        "&$orderby=datacreationdate desc"
    )

    try:
        response = requests.get(url, verify=False, timeout=20)
        response.raise_for_status()
        data = response.json()

        # 儲存檔案
        with open(RAW_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 確認資料範圍
        if "records" in data and data["records"]:
            dates = [r["datacreationdate"] for r in data["records"] if "datacreationdate" in r]
            if dates:
                print(f"📅 資料時間範圍: {min(dates)} ~ {max(dates)}")

        print(f"✅ 過去 6 個月原始 JSON 資料已儲存到 {RAW_PATH}")
        return data

    except Exception as e:
        print("⚠️ 下載資料失敗，使用本地 JSON (如果存在)")
        if os.path.exists(RAW_PATH):
            with open(RAW_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data
        else:
            print("❌ 本地 JSON 檔案不存在，請先手動下載")
            return None
