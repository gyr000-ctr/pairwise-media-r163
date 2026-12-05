import math
import time

import pytest

import q25_anim_tween_line
from q25_anim_tween_line import TweenTimeline

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return TweenTimeline()


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    t = TweenTimeline()
    for i in range(5000):
        t.add("t%d" % i, i * 0.01, 0.01, 0.0, 1.0)
    for i in range(150000):
        t.value("t%d" % (i % 5000), i * 0.001)
    for i in range(20000):
        t.active(i * 0.002)


CASES = [
    ("empty_active", lambda: _s().active(0.0) == []),
    ("before", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 10.0), t.value('a', 0.5))[1]) == 0.0),
    ("at_start", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 10.0), t.value('a', 1.0))[1]) == 0.0),
    ("mid", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 10.0), t.value('a', 2.0))[1]) == 5.0),
    ("at_end", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 10.0), t.value('a', 3.0))[1]) == 10.0),
    ("after", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 10.0), t.value('a', 9.0))[1]) == 10.0),
    ("active_one", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 1.0), t.add('b', 0.0, 1.0, 0.0, 1.0), t.add('c', 5.0, 1.0, 0.0, 1.0), t.active(1.5))[3]) == ['a']),
    ("active_overlap", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 1.0), t.add('b', 2.0, 2.0, 0.0, 1.0), t.active(2.5))[2]) == ['a', 'b']),
    ("active_boundary", lambda: _run(lambda t: (t.add('a', 1.0, 2.0, 0.0, 1.0), t.add('b', 0.0, 1.0, 0.0, 1.0), t.active(1.0))[2]) == ['a']),
    ("remove", lambda: _run(lambda t: (t.add('a', 0.0, 1.0, 0.0, 1.0), t.remove('a'), _raises(lambda: t.value('a', 0.5)))[1:]) == (True, True)),
    ("remove_unknown", lambda: _run(lambda t: (t.add('a', 0.0, 1.0, 0.0, 1.0), t.remove('zz'))[1]) is False),
    ("duplicate_add", lambda: _run(lambda t: (t.add('a', 0.0, 1.0, 0.0, 1.0), _raises(lambda: t.add('a', 2.0, 1.0, 0.0, 1.0)))[1])),
    ("bad_spec", lambda: _run(lambda t: (t.add('ok', 0.0, 1.0, 0.0, 1.0), all([_raises(lambda: t.add('x1', 0.0, 0.0, 0.0, 1.0)), _raises(lambda: t.add('x2', 0.0, -1.0, 0.0, 1.0)), _raises(lambda: t.add('x3', 0.0, math.nan, 0.0, 1.0)), _raises(lambda: t.add('x4', -1.0, 1.0, 0.0, 1.0)), _raises(lambda: t.add('x5', 0.0, 1.0, math.nan, 1.0)), _raises(lambda: t.add('x6', 0.0, 1.0, True, 1.0)), _raises(lambda: t.add('x7', True, 1.0, 0.0, 1.0)), _raises(lambda: t.add('', 0.0, 1.0, 0.0, 1.0))]))[1])),
    ("bad_now", lambda: _run(lambda t: (t.add('a', 0.0, 1.0, 0.0, 1.0), all([_raises(lambda: t.value('a', -0.1)), _raises(lambda: t.active(math.nan)), _raises(lambda: t.value('a', True))]))[1])),
    ("perf_150k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
