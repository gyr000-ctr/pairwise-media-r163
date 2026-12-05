# q25_anim_crossfade

## 题面（可直接粘贴）

实现 CrossfadeBlend：用一条两段式淡化状态把权重从旧动画连续过渡到新动画。规格：begin(from_clip, to_clip, now, duration) 启动一次淡化，两个片段名必须为非空字符串且不相同，duration 为正有限数，重复调用会丢弃旧淡化并从 now 重新开始；progress(now) 返回线性进度并夹到 [0,1]；weights(now) 返回 {from_clip: 1-p, to_clip: p}，未启动时返回空字典；dominant(now) 在 p<0.5 时返回 from_clip、否则返回 to_clip，未启动返回 None；active(now) 只在 now 小于起始时刻加时长时为 True。结构性要求：状态只能用 (旧片段, 新片段, 起始时刻, 时长) 四元组表示，权重必须是同一个 p 的互补值，禁止分别维护两条独立的时间曲线。硬性能：15 万次 begin 重启之后执行 10 万次 weights 与 10 万次 dominant，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_anim_crossfade/。 验收：cd q25_anim_crossfade && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_anim_crossfade && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
