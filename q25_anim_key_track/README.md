# q25_anim_key_track

## 题面（可直接粘贴）

实现 KeyframeTrack：用严格递增的关键帧序列做线性采样，任意查询都走二分定位。规格：构造时 keys 与 values 等长且非空，keys 必须有限且严格递增，values 必须有限；add(key, value) 在键已存在时替换值并返回 True，否则按序插入并返回 False；sample(key) 在首帧之前返回首值、末帧之后返回末值、两帧之间线性插值、恰好等于某帧时返回该帧值；keys() 返回递增键列表副本；remove(key) 删除键并返回是否删除，删除唯一样本抛 ValueError。结构性要求：必须用升序键数组加 bisect 二分定位采样区间，禁止线性扫描键表。硬性能：2 万帧轨道上执行 20 万次 sample，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_anim_key_track/。 验收：cd q25_anim_key_track && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_anim_key_track && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
