from pathlib import Path

import json

# 数据目录使用相对路径：从启动服务时的当前工作目录开始查找/创建 `data`。
DATA_DIR = Path("data")

# 所有 issue 数据都保存在这个 JSON 文件中。
DATA_FILE = DATA_DIR / "issues.json"


def load_data():
    """从 JSON 文件读取 issue 列表。

    文件不存在时返回空列表，方便首次启动后直接使用创建接口。
    """
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r') as f:
            content = f.read()

            # 空文件不尝试 json.loads，避免 JSONDecodeError。
            if (content.strip()):
                return json.loads(content)

    return []


def save_data(data):
    """把完整 issue 列表写回 JSON 文件。"""
    # parents=True 确保 data 目录不存在时会自动创建。
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # indent=2 让生成的 JSON 更容易人工查看和排查问题。
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)
