# -*- coding: utf-8 -*-
"""
Created on Sep. 2025

@author: Steven Lin
"""

# clean_data.py
import pandas as pd
import os
import json

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_PATH = os.path.join(BASE_DIR, "data", "air_quality_raw.json")
CLEAN_PATH = os.path.join(BASE_DIR, "data", "air_quality_clean.json")

def clean_air_quality_json():
    """
    清理原始 JSON，保留 sitename、county、aqi、datacreationdate
    移除缺失或非數字 aqi，去重複，存到 data/air_quality_clean.json
    """
    if not os.path.exists(RAW_PATH):
        print(f"❌ 原始檔案不存在: {RAW_PATH}")
        return None

    with open(RAW_PATH, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    df = pd.json_normalize(raw_data['records'])
    print("原始欄位:", df.columns.tolist())

    # 選擇欄位
    df = df[['sitename', 'county', 'aqi', 'datacreationdate']]

    # 清理 aqi
    df = df[pd.to_numeric(df['aqi'], errors='coerce').notna()]
    df = df.drop_duplicates()
    df['aqi'] = df['aqi'].astype(int)

    # 儲存清理後 JSON（lines=True）
    df.to_json(CLEAN_PATH, orient='records', force_ascii=False, lines=True)
    print(f"✅ 清理後資料已儲存到 {CLEAN_PATH}")

    return df


