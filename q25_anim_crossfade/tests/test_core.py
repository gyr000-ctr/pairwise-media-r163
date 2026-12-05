import math
import time

import pytest

import q25_anim_crossfade
from q25_anim_crossfade import CrossfadeBlend

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return CrossfadeBlend()


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    c = CrossfadeBlend()
    for i in range(150000):
        c.begin("a", "b", 0.0, 1.0)
        c.begin("b", "a", 0.0, 1.0)
    for i in range(100000):
        c.weights(i * 0.00001)
        c.dominant(i * 0.00001)


CASES = [
    ("empty_state", lambda: _run(lambda c: (c.weights(0.0), c.dominant(0.0), c.active(0.0))) == ({}, None, False)),
    ("begin_start", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.weights(0.0))[1]) == {'a': 1.0, 'b': 0.0}),
    ("mid", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.weights(1.0))[1]) == {'a': 0.5, 'b': 0.5}),
    ("at_end", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.weights(2.0))[1]) == {'a': 0.0, 'b': 1.0}),
    ("after", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.weights(9.0))[1]) == {'a': 0.0, 'b': 1.0}),
    ("before_start", lambda: _run(lambda c: (c.begin('a', 'b', 5.0, 2.0), c.weights(1.0))[1]) == {'a': 1.0, 'b': 0.0}),
    ("progress", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.progress(0.5))[1]) == 0.25),
    ("dominant_from", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.dominant(0.9))[1]) == 'a'),
    ("dominant_tie", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.dominant(1.0))[1]) == 'b'),
    ("active", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 2.0), c.active(1.999), c.active(2.0))[1:]) == (True, False)),
    ("restart", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 4.0), c.begin('c', 'd', 1.0, 2.0), c.weights(2.0))[2]) == {'c': 0.5, 'd': 0.5}),
    ("weights_sum", lambda: _run(lambda c: (c.begin('a', 'b', 0.0, 3.0), abs(sum(c.weights(1.0).values()) - 1.0) < 1e-9)[1])),
    ("bad_clip", lambda: (lambda c: all([_raises(lambda: c.begin('', 'b', 0.0, 1.0)), _raises(lambda: c.begin('a', 'a', 0.0, 1.0)), _raises(lambda: c.begin(1, 'b', 0.0, 1.0))]))(_s())),
    ("bad_spec", lambda: (lambda c: all([_raises(lambda: c.begin('a', 'b', 0.0, 0.0)), _raises(lambda: c.begin('a', 'b', 0.0, -1.0)), _raises(lambda: c.begin('a', 'b', 0.0, math.nan)), _raises(lambda: c.begin('a', 'b', -1.0, 1.0)), _raises(lambda: c.begin('a', 'b', math.nan, 1.0)), _raises(lambda: c.begin('a', 'b', 0.0, True))]))(_s())),
    ("perf_100k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
