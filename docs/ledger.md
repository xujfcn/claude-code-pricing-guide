# Recalculate a task from a normalized ledger

Python 3.10+, no dependencies. Start with explicitly synthetic data:

```bash
python tools/calculate.py examples/synthetic-ledger.csv --rates data/rates-2026-10-12.json
```

The fixture contains two successful requests and one failed attempt. They are constructed examples, not customer records or a typical coding-task benchmark. Actual charges are blank, so the calculator returns actual_usd=null instead of inventing a measured bill.

## Token buckets must not overlap

| CSV field | Meaning |
|---|---|
| request_id | Local unique alias, not a customer/account identifier |
| model | Exact ID in the chosen rate snapshot |
| status | success or failed; both remain in the cost total |
| uncached_input | Input tokens charged at the ordinary input rate |
| output | All output tokens charged at the output rate, including any billed reasoning tokens |
| cache_read | Input tokens charged at the cache-read rate |
| cache_write | Input tokens charged at one verified cache-creation rate |
| other_usd | Explicit additional fees; do not hide tools/image/context surcharges |
| actual_usd | Optional actual ledger charge; blank means unknown, not zero |

OpenAI-compatible usage commonly includes cached tokens within prompt_tokens: subtract the verified cached count to obtain ordinary uncached input. Anthropic-style usage may report cache_creation_input_tokens and cache_read_input_tokens separately from input_tokens. Inspect the exact provider response rather than applying the same subtraction to both. Some gateways normalize fields differently.

If cache creation has multiple TTL tiers, long-context pricing changes mid-task, or rates/account groups change, split the data into correctly rated ledgers; this small calculator does not infer those rules. The included snapshot leaves cache_write unknown and refuses nonzero cache-write usage until you supply a verified rate. It also rejects duplicate IDs, negative/non-finite values and fractional token counts.

The price source is Crazyrouter's public feed for the default group, not an independently verified official provider quote. The observed date and group travel with the output. Actual invoicing/rounding can differ; compare the actual_usd field and explain discrepancies.

## Collect a useful experiment

Use the [three fixed tasks](../benchmarks/README.md). Save client/model version, starting commit or fixture hash, task ID, attempt ID, pass/fail, cold/warm condition and every request including retries. First use three runs per task as exploratory evidence. Report failures and all attempts, not only the cheapest successful run.

中文：四类 token 必须互斥；不要把缓存 token 同时算作普通输入。失败尝试也要保留，未知账单不能填 0，估算不等于实扣。样例是构造数据；真实实验需要完整调用与扣费记录，不能直接把样例金额宣传成用户完成任务的成本。

## One observed request, with an estimated price

Unlike the synthetic fixture, [this ledger](../examples/observed-minimal-request.csv) uses actual usage from a maintainer's successful minimal Messages request on 2026-10-12: 11 input tokens, 4 output tokens, no cache tokens. [Source usage](../data/observed-usage-2026-10-12.json).

```bash
python tools/calculate.py examples/observed-minimal-request.csv --rates data/rates-2026-10-12.json
```

At the included default-group snapshot, the estimate is $0.00010075. The actual account charge was not collected and remains null. This is a connectivity check, **not the cost of completing a coding task**. It demonstrates how observed usage and measured billing are kept separate.
