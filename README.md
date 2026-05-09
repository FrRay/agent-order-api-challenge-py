# agent-order-challenge

故意脆弱的订单创建函数，用于 AI Agent 加固挑战。

零依赖，纯 Python，clone 即跑。

## 快速开始

```bash
# 初始状态：只有 happy path 通过
python3 -m unittest tests.test_orders -v    # 1 passed

# Judge 评测：初始 12 failed（只有 happy path 通过）
python3 -m unittest tests.test_judge -v     # 12 failed, 1 passed
```

## 任务

详见 [AGENT_TASK.md](./AGENT_TASK.md)