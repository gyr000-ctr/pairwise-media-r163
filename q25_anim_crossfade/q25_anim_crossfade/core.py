"""交叉淡化权重混合（初始未实现，仅标准库）。"""


class CrossfadeBlend:
    """交叉淡化权重混合"""

    def __init__(self):
        """空淡化状态"""
        raise NotImplementedError

    def begin(self, from_clip, to_clip, now, duration):
        """启动或重启一次交叉淡化"""
        raise NotImplementedError

    def progress(self, now):
        """线性进度，夹到 [0, 1]"""
        raise NotImplementedError

    def weights(self, now):
        """两个片段互补权重字典"""
        raise NotImplementedError

    def dominant(self, now):
        """当前主导片段名"""
        raise NotImplementedError

    def active(self, now):
        """淡化是否仍在进行"""
        raise NotImplementedError
