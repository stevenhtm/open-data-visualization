# -*- coding: utf-8 -*-
"""
Created on Sep. 2025

@author: Steven Lin
"""

# main.py
from fetch_data import fetch_air_quality_json
from clean_data import clean_air_quality_json
from visualize import plot_monthly_avg, plot_city_comparison

def main():
    print("=== 開始執行空氣品質資料分析專題 ===")

    print("Step 1: 擷取最新資料...")
    fetch_air_quality_json()

    print("Step 2: 清理資料...")
    clean_air_quality_json()

    print("Step 3: 生成圖表...")
    plot_monthly_avg()
    plot_city_comparison()

    print("=== 專題執行完成 ===")

if __name__ == "__main__":
    main()
