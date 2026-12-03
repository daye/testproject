# testproject2

用于常规测试验证的示例项目（需求 #19）。

## 结构
- `sample_utils.py`：示例函数 `add`、`greet`（含异常输入校验）
- `tests/test_sample_utils.py`：基于标准库 `unittest` 的自动化测试

## 运行测试
```bash
python -m unittest discover -s tests -v
```
