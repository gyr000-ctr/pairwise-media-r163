"""关键帧二分采样（初始未实现，仅标准库）。"""


class KeyframeTrack:
    """关键帧二分采样"""

    def __init__(self, keys, values):
        """严格递增关键帧与对应值"""
        raise NotImplementedError

    def add(self, key, value):
        """替换已存在键或有序插入，返回是否替换"""
        raise NotImplementedError

    def sample(self, key):
        """按关键帧线性采样"""
        raise NotImplementedError

    def keys(self):
        """递增键列表副本"""
        raise NotImplementedError

    def remove(self, key):
        """删除键并返回是否删除"""
        raise NotImplementedError
