import os
import streamlit as st

# 优先使用 Streamlit Cloud 的 secrets（部署环境）
try:
    DEEPSEEK_API_KEY = st.secrets["DEEPSEEK_API_KEY"]
except (KeyError, AttributeError):
    # 本地开发时从 .env 文件读取
    from dotenv import load_dotenv
    load_dotenv()
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
    if not DEEPSEEK_API_KEY:
        st.error("请在 .env 文件中配置有效的 DEEPSEEK_API_KEY")

DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-chat"