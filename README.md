# AI 反诈普法智能助手

基于 Streamlit + DeepSeek API + RAG 的反诈普法问答助手，支持案例库检索与上传。

## 快速开始

### 1. 安装依赖

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

首次运行会自动下载中文向量模型 `shibing624/text2vec-base-chinese`，可能需要几分钟。

### 2. 配置 API Key

复制环境变量模板并填入你的 DeepSeek API Key：

```bash
cp .env.example .env
# 编辑 .env，填入 DEEPSEEK_API_KEY
```

API Key 可在 [DeepSeek 开放平台](https://platform.deepseek.com) 注册获取。

### 3. 启动应用

```bash
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`。

## 项目结构

| 文件 | 说明 |
|------|------|
| `app.py` | Streamlit 主界面 |
| `config.py` | API 配置 |
| `model.py` | DeepSeek 调用封装 |
| `prompts.py` | 系统提示词 |
| `rag_utils.py` | 案例库加载与向量检索 |
| `data/` | 案例文件目录（首次运行自动生成示例） |

## 功能

- 对话式反诈咨询与法律解读
- 基于 Chroma 的案例 RAG 检索
- 侧边栏上传 txt/csv 案例文件并重建知识库
