# q25_anim_bone_tree

## 题面（可直接粘贴）

实现 BoneHierarchy：在父子骨骼树上把局部平移与旋转逐级累积成世界变换。规格：parents 把骨骼名映射到父骨骼名或 None，缺失父骨骼与成环都抛 ValueError；set_local(name, dx, dy, rot) 设置局部平移与局部旋转弧度，坐标与角度必须有限；world(name) 返回 (x, y, rot)，其中子局部平移先按父世界旋转旋转再叠加到父世界平移上，角度直接相加且不做归一化；depth(name) 返回到根的边数；children(name) 返回按字典序排序的直接子骨骼名列表。结构性要求：必须缓存每根骨骼的世界变换并带全局纪元计数，set_local 只递增纪元、O(1) 让所有缓存失效，禁止每次 world 都从根重算整条链。硬性能：4000 根骨骼的链上设置全部局部变换后执行 20 万次 world 查询，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_anim_bone_tree/。 验收：cd q25_anim_bone_tree && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_anim_bone_tree && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
