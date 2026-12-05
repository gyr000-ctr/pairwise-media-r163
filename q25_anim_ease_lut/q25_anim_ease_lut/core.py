"""缓动曲线查表缓存（初始未实现，仅标准库）。"""


class EasingLUT:
    """缓动曲线查表缓存"""

    def __init__(self, samples):
        """samples: 采样段数，不小于 1 的整数"""
        raise NotImplementedError

    def eval(self, kind, t):
        """在 t 处求缓动值，按 kind 惰性建表并缓存"""
        raise NotImplementedError

    def cache_size(self):
        """已缓存的 kind 数量"""
        raise NotImplementedError

    def invalidate(self, kind):
        """删除单个 kind 的缓存，返回是否删除"""
        raise NotImplementedError

    def clear(self):
        """清空全部缓存"""
        raise NotImplementedError
