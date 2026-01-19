import streamlit as st
import pandas as pd
import numpy as np

# 1. 網頁標題
st.title("📊 我的第一個 Python 網頁 App")
st.write("歡迎！這是我用 Streamlit 做出來的，完全不用寫 HTML 喔！")

# 2. 互動元件：輸入名字
user_name = st.text_input("請問你的名字是？", "訪客")
if user_name:
    st.success(f"你好，{user_name}！準備好來看數據了嗎？")

# 3. 互動元件：拉桿 (Slider)
days = st.slider("請選擇要看幾天的數據？", 1, 30, 7)

# 4. 產生數據並畫圖
st.subheader(f"最近 {days} 天的數據趨勢")
# 這裡用亂數模擬股票或銷售數據
data = pd.DataFrame(
    np.random.randn(days, 3),
    columns=['台積電', '聯發科', '鴻海']
)

# 5. 一行指令畫出折線圖
st.line_chart(data)

# 6. 側邊欄 (Sidebar)
st.sidebar.header("設定")
st.sidebar.write("這裡是側邊欄，通常用來放選單。")
check = st.sidebar.checkbox("開啟暗黑模式 (假裝的)")
if check:
    st.sidebar.write("😎 酷喔！")
