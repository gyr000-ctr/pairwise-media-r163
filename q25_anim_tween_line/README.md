# q25_anim_tween_line

## 题面（可直接粘贴）

实现 TweenTimeline：在一条时间线上管理互相重叠的补间，支持按名字取值和按时刻查活跃集合。规格：add(name, start, duration, v0, v1) 登记一段补间，name 为非空字符串且不可重复，start 非负有限、duration 为正有限、v0 与 v1 有限；value(name, now) 在 now 不晚于 start 时返回 v0、不早于 start+duration 时返回 v1、其间线性插值；active(now) 返回此刻满足 start <= now < start+duration 的名字列表并按字典序排序；remove(name) 删除补间并返回是否删除；未知名字的 value 抛 ValueError。结构性要求：必须额外维护一份按 start 排序的平行键序列，active 用 bisect 定位候选窗口并只扫描窗内候选，禁止每次都遍历所有补间。硬性能：5000 条错开补间上执行 15 万次 value 与 2 万次 active，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_anim_tween_line/。 验收：cd q25_anim_tween_line && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_anim_tween_line && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
