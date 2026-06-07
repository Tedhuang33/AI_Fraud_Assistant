import time

from openai import AuthenticationError, OpenAI

from config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL


def call_deepseek(system_prompt, user_message, temperature=0.7, max_retries=3):
    if not DEEPSEEK_API_KEY:
        return "Error: 请在 .env 文件中配置有效的 DEEPSEEK_API_KEY。"

    client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)

    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model=DEEPSEEK_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=temperature,
                timeout=15,
            )
            return response.choices[0].message.content
        except AuthenticationError:
            return "Error: API Key 无效，请检查 .env 文件中的 DEEPSEEK_API_KEY。"
        except Exception as e:
            if attempt == max_retries - 1:
                return f"调用失败：{str(e)}"
            time.sleep(2 ** attempt)
