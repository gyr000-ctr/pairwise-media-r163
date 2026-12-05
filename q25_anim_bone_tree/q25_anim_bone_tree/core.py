"""骨骼层级世界变换（初始未实现，仅标准库）。"""


class BoneHierarchy:
    """骨骼层级世界变换"""

    def __init__(self, parents):
        """parents: 骨骼名 -> 父骨骼名或 None"""
        raise NotImplementedError

    def set_local(self, name, dx, dy, rot):
        """设置局部平移与局部旋转弧度"""
        raise NotImplementedError

    def world(self, name):
        """返回 (x, y, rot) 世界变换"""
        raise NotImplementedError

    def depth(self, name):
        """到根的边数"""
        raise NotImplementedError

    def children(self, name):
        """直接子骨骼，按字典序"""
        raise NotImplementedError
