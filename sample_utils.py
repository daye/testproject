"""用于常规测试验证的示例模块（需求 #19 / 任务 #43）。"""


def add(a, b):
    """返回两个数字之和；非数字输入抛出 TypeError。"""
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"add() 仅支持 int/float，收到: {type(value).__name__}")
    return a + b


def greet(name):
    """返回问候语；空白或非字符串输入抛出 ValueError。"""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name 必须是非空字符串")
    return f"Hello, {name.strip()}!"
