# pairwise-anchor-scroll-offset

## 领域

应用开发

## 主题

锚点跳转与固定头部遮挡

## 说明

滚动按工具栏偏移、位置按内容重算、链接按规范编码。

## 目录

- `web/__init__.py`
- `web/anchorjump.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_anchorjump.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
