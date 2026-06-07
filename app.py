import os

import streamlit as st

from model import call_deepseek
from prompts import SYSTEM_PROMPT
from rag_utils import get_retriever

st.set_page_config(page_title="AI反诈普法智能助手", page_icon="🛡️")
st.title("🛡️ AI 反诈普法智能助手")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "retriever" not in st.session_state:
    try:
        st.session_state.retriever = get_retriever()
    except Exception as e:
        st.error(f"知识库加载失败：{e}")
        st.session_state.retriever = None

with st.sidebar:
    st.header("设置")
    temperature = st.slider("模型温度", 0.0, 1.0, 0.7, 0.1)
    st.header("案例库管理")
    uploaded_files = st.file_uploader(
        "上传案例文件 (txt, csv)", type=["txt", "csv"], accept_multiple_files=True
    )
    if uploaded_files:
        os.makedirs("data", exist_ok=True)
        for uploaded_file in uploaded_files:
            with open(os.path.join("data", uploaded_file.name), "wb") as f:
                f.write(uploaded_file.getbuffer())
        st.success("文件已上传，正在重建知识库...")
        try:
            st.session_state.retriever = get_retriever()
            st.success("知识库已更新！")
        except Exception as e:
            st.error(f"重建知识库失败：{e}")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("描述你遇到的可疑情况..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    context = ""
    if st.session_state.retriever:
        with st.spinner("正在检索相关案例..."):
            try:
                docs = st.session_state.retriever.invoke(prompt)
                context = "\n\n".join(
                    [
                        d.page_content if hasattr(d, "page_content") else str(d)
                        for d in docs
                    ]
                )
            except Exception as e:
                st.error(f"检索失败：{e}")

    full_user_message = f"用户问题：{prompt}"
    if context:
        full_user_message += f"\n\n参考案例：\n{context}"

    with st.spinner("正在分析诈骗特征并检索法律依据..."):
        response = call_deepseek(SYSTEM_PROMPT, full_user_message, temperature=temperature)

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
