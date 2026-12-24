# 赏金机器人 🤖

一个在 GitHub 和其他 Web3 平台上搜索赏金任务的机器人。

## 功能
- 搜索闪电网络赏金 (Sats)。
- 搜索 USDC 托管赏金。
- 搜索 Aigen Protocol 和 ARC 上的赏金。
- 过滤潜在的诈骗和“赏金农场”（没有合并 PR 的仓库）。
- 自动在自己的仓库中创建 issue，以通知新的赏金任务。

## 配置
机器人需要一个具有 `repo` 和 `issues` 权限的 GitHub 个人访问令牌 (PAT)，存储在 `PAT_TOKEN` 环境变量中。

## 使用
使用 Python 运行机器人：
```bash
python bounty_bot.py
python search_web3_bounties.py
```

## 付款详情
开发者位于古巴，由于经济限制，更倾向于使用加密货币接收付款。
- BTC: `bc1qt3rukpe7qp737zj5j5xpxxmcqv90cfefhg5e00`
- ETH: `0xA5E6eB31868A85127B1ED82b8C760193356206ED`
- LTC: `ltc1qdyyg99l8ehp9aj4ehzvmefglmpl9750226k7ne`
- Lightning: `chieftrait089@walletofsatoshi.com`