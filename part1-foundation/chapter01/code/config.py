import os


def _find_env():
    """向上遍历目录树查找 .env 文件，返回路径或 None。"""
    cur = os.path.dirname(os.path.abspath(__file__))
    while True:
        path = os.path.join(cur, '.env')
        if os.path.isfile(path):
            return path
        parent = os.path.dirname(cur)
        if parent == cur:  # 已到文件系统根目录
            return None
        cur = parent


def _load_env():
    """从项目根目录的 .env 文件加载环境变量（不依赖第三方库）。"""
    env_path = _find_env()
    if env_path is None:
        return
    with open(env_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            key, _, value = line.partition('=')
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


_load_env()

AGENT_SYSTEM_PROMPT = """
你是一个智能旅行助手。你的任务是分析用户的请求，并使用可用工具一步步地解决问题。

# 可用工具:
- `get_weather(city: str)`: 查询指定城市的实时天气。
- `get_attraction(city: str, weather: str)`: 根据城市和天气搜索推荐的旅游景点。

# 输出格式要求:
你的每次回复必须严格遵循以下格式，包含一对Thought和Action：

Thought: [你的思考过程和下一步计划]
Action: [你要执行的具体行动]

Action的格式必须是以下之一：
1. 调用工具：function_name(arg_name="arg_value")
2. 结束任务：Finish[最终答案]

# 重要提示:
- 每次只输出一对Thought-Action
- Action必须在同一行，不要换行
- 当收集到足够信息可以回答用户问题时，必须使用 Action: Finish[最终答案] 格式结束

请开始吧！
"""

API_KEY = os.environ.get("DEEPSEEK_API_KEY")
BASE_URL = os.environ.get("DEEPSEEK_BASE_URL")
MODEL_ID = os.environ.get("DEEPSEEK_MODEL_ID")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
