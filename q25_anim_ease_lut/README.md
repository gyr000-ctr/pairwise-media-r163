# q25_anim_ease_lut

## 题面（可直接粘贴）

实现 EasingLUT：按种类惰性烘焙缓动采样表，之后每次求值只做查表与一次线性插值。规格：samples 为不小于 1 的整数；eval(kind, t) 在 t 属于 [0,1] 时返回缓动值，kind 支持 linear、quad、smooth，分别对应 x、x*x、x*x*(3-2x)；首次使用某个 kind 时生成 samples+1 个采样值并缓存，之后复用；cache_size() 返回已缓存的 kind 数量；invalidate(kind) 删除单个缓存并返回是否删除；clear() 清空全部缓存。结构性要求：采样表必须按 kind 懒加载并缓存，同一 kind 只允许计算一次，禁止每次 eval 都重算 samples+1 个采样点。硬性能：samples 为 64 时执行 30 万次交替 kind 的 eval，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_anim_ease_lut/。 验收：cd q25_anim_ease_lut && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_anim_ease_lut && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
