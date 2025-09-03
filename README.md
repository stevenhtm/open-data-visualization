# 空氣品質指標 (AQI) 分析

## 專案目的
分析台灣各縣市的 AQI 變化趨勢，並製作視覺化圖表。

## 資料來源
政府開放資料平台: [EPA AQI 資料](https://data.gov.tw/dataset/aqi)

## 功能
1. 自動下載 AQI CSV 資料
2. 清理資料、處理缺失值與異常值
3. 分析每月平均 AQI 與各縣市比較
4. 生成折線圖與長條圖

## 執行方式
1. 安裝套件: `pip install -r requirements.txt`
2. 執行主程式: `python scripts/main.py`
3. 查看生成圖表: `charts/` 資料夾
