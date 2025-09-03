# -*- coding: utf-8 -*-
"""
Created on Sep. 2025

@author: Steven Lin
"""

# visualize.py
import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------------------
# 中文顯示設定
plt.rcParams['font.family'] = 'Microsoft JhengHei'  # Windows 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False          # 負號正常顯示
# ------------------------------

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CLEAN_PATH = os.path.join(BASE_DIR, "data", "air_quality_clean.json")
IMG_PATH = os.path.join(BASE_DIR, "charts")

def plot_monthly_avg():
    """
    繪製每月平均 AQI 折線圖
    """
    os.makedirs(IMG_PATH, exist_ok=True)

    df = pd.read_json(CLEAN_PATH, lines=True)
    df['datacreationdate'] = pd.to_datetime(df['datacreationdate'])

    # 用 YYYY-MM 字串分組
    df['month'] = df['datacreationdate'].dt.strftime('%Y-%m')
    monthly_avg = df.groupby('month')['aqi'].mean().sort_index()

    # 檢查資料
    print("各月份平均 AQI：\n", monthly_avg)

    # 畫圖
    plt.figure(figsize=(10,5))
    monthly_avg.plot(marker='o')
    plt.title("每月平均 AQI")
    plt.xlabel("月份")
    plt.ylabel("AQI")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_PATH, "monthly_avg.png"))
    plt.close()
    print(f"✅ 每月平均 AQI 圖表已輸出到 {IMG_PATH}/monthly_avg.png")

def plot_city_comparison():
    """
    繪製各縣市平均 AQI 長條圖
    """
    os.makedirs(IMG_PATH, exist_ok=True)

    df = pd.read_json(CLEAN_PATH, lines=True)
    city_avg = df.groupby('county')['aqi'].mean().sort_values(ascending=False)

    # 檢查資料
    print("各縣市平均 AQI：\n", city_avg)

    plt.figure(figsize=(12,6))
    city_avg.plot(kind='bar', color='skyblue')
    plt.title("各縣市平均 AQI")
    plt.xlabel("縣市")
    plt.ylabel("AQI")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_PATH, "city_comparison.png"))
    plt.close()
    print(f"✅ 各縣市平均 AQI 圖表已輸出到 {IMG_PATH}/city_comparison.png")
