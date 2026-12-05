"""重叠补间时间线（初始未实现，仅标准库）。"""


class TweenTimeline:
    """重叠补间时间线"""

    def __init__(self):
        """空时间线"""
        raise NotImplementedError

    def add(self, name, start, duration, v0, v1):
        """登记一段补间"""
        raise NotImplementedError

    def value(self, name, now):
        """now 时刻的插值结果"""
        raise NotImplementedError

    def active(self, now):
        """此刻活跃的名字，按字典序"""
        raise NotImplementedError

    def remove(self, name):
        """删除补间并返回是否删除"""
        raise NotImplementedError
