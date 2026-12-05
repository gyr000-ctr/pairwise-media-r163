import math
import time

import pytest

import q25_anim_bone_tree
from q25_anim_bone_tree import BoneHierarchy

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return BoneHierarchy({"root": None, "spine": "root", "arm": "spine", "hand": "arm"})


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _close(a, b):
    return all(abs(x - y) < 1e-9 for x, y in zip(a, b))


def _bench():
    parents = {"b0": None}
    for i in range(1, 4000):
        parents["b%d" % i] = "b%d" % (i - 1)
    h = BoneHierarchy(parents)
    for i in range(4000):
        h.set_local("b%d" % i, 1.0, 0.0, 0.0)
    total = 0.0
    for i in range(200000):
        total += h.world("b%d" % (i % 4000))[0]


CASES = [
    ("root_default", lambda: _s().world('root') == (0.0, 0.0, 0.0)),
    ("root_local", lambda: _run(lambda h: (h.set_local('root', 3.0, 4.0, 0.0), h.world('root'))[1]) == (3.0, 4.0, 0.0)),
    ("child_translate", lambda: _run(lambda h: (h.set_local('root', 10.0, 0.0, 0.0), h.set_local('spine', 5.0, 0.0, 0.0), h.world('spine'))[2]) == (15.0, 0.0, 0.0)),
    ("child_rotate", lambda: _run(lambda h: (h.set_local('root', 10.0, 0.0, math.pi / 2.0), h.set_local('spine', 5.0, 0.0, 0.0), _close(h.world('spine'), (10.0, 5.0, math.pi / 2.0)))[2])),
    ("chain", lambda: _run(lambda h: (h.set_local('root', 1.0, 0.0, 0.0), h.set_local('spine', 1.0, 0.0, 0.0), h.set_local('arm', 1.0, 0.0, 0.0), h.set_local('hand', 1.0, 0.0, 0.0), h.world('hand'))[4]) == (4.0, 0.0, 0.0)),
    ("rot_accum", lambda: _run(lambda h: (h.set_local('root', 0.0, 0.0, 2.0), h.set_local('spine', 0.0, 0.0, 2.0), _close(h.world('spine'), (0.0, 0.0, 4.0)))[2])),
    ("depth", lambda: _run(lambda h: (h.depth('root'), h.depth('spine'), h.depth('hand'))) == (0, 1, 3)),
    ("children", lambda: _run(lambda h: (h.children('root'), h.children('arm'), h.children('hand'))) == (['spine'], ['hand'], [])),
    ("epoch_invalidate", lambda: _run(lambda h: (h.set_local('spine', 5.0, 0.0, 0.0), h.world('hand')[0], h.set_local('root', 10.0, 0.0, 0.0), h.world('hand')[0])[1::2]) == (5.0, 15.0)),
    ("overwrite", lambda: _run(lambda h: (h.set_local('root', 1.0, 0.0, 0.0), h.world('spine')[0], h.set_local('root', 2.0, 0.0, 0.0), h.world('spine')[0])[1::2]) == (1.0, 2.0)),
    ("unknown_name", lambda: _run(lambda h: (h.depth('root'), _raises(lambda: h.world('nope')))[1])),
    ("unknown_local", lambda: _run(lambda h: (h.world('root'), _raises(lambda: h.set_local('nope', 0.0, 0.0, 0.0)))[1])),
    ("bad_parents", lambda: (lambda h: all([_raises(lambda: h.world('r')), _raises(lambda: BoneHierarchy({'a': 'ghost'})), _raises(lambda: BoneHierarchy({'a': 'b', 'b': 'a'})), _raises(lambda: BoneHierarchy({'a': 'a'}))]))(BoneHierarchy({}))),
    ("bad_local", lambda: _run(lambda h: (h.world('root'), all([_raises(lambda: h.set_local('root', math.nan, 0.0, 0.0)), _raises(lambda: h.set_local('root', 0.0, math.inf, 0.0)), _raises(lambda: h.set_local('root', 0.0, 0.0, True))]))[1])),
    ("perf_200k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
