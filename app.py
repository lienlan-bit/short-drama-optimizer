import streamlit as st
import streamlit.components.v1 as components

# 设置宽屏模式和页面标题
st.set_page_config(page_title="海外短剧工作台（投手版）", layout="wide")

# 隐藏 Streamlit 默认多余的顶部留白与页脚
st.markdown(
    """
    <style>
        .block-container { padding: 0rem !important; max-width: 100% !important; }
        header[data-testid="stHeader"] { display: none; }
        footer { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# 读取同目录下的 index.html 文件并全屏嵌入
with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=960, scrolling=True)