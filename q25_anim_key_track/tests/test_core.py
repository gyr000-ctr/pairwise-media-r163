import math
import time

import pytest

import q25_anim_key_track
from q25_anim_key_track import KeyframeTrack

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return KeyframeTrack([0.0, 10.0], [0.0, 100.0])


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    t = KeyframeTrack([float(i) for i in range(20000)], [float(i) for i in range(20000)])
    for i in range(200000):
        t.sample(float(i % 20000) + 0.5)


CASES = [
    ("single", lambda: KeyframeTrack([0.0], [5.0]).sample(999.0) == 5.0),
    ("exact", lambda: _s().sample(10.0) == 100.0),
    ("before", lambda: _s().sample(-5.0) == 0.0),
    ("after", lambda: _s().sample(20.0) == 100.0),
    ("mid", lambda: _s().sample(5.0) == 50.0),
    ("third", lambda: abs(KeyframeTrack([0.0, 3.0], [0.0, 1.0]).sample(2.0) - 2.0 / 3.0) < 1e-9),
    ("insert", lambda: _run(lambda t: (t.add(5.0, 50.0), t.keys())) == (False, [0.0, 5.0, 10.0])),
    ("replace", lambda: _run(lambda t: (t.add(10.0, 7.0), t.sample(10.0), len(t.keys()))) == (True, 7.0, 2)),
    ("remove", lambda: _run(lambda t: (t.remove(10.0), t.keys())) == (True, [0.0])),
    ("remove_unknown", lambda: _run(lambda t: (t.sample(1.0), t.remove(3.0))[1]) is False),
    ("remove_last", lambda: _run(lambda t: (t.sample(1.0), _raises(lambda: KeyframeTrack([1.0], [1.0]).remove(1.0)))[1])),
    ("sorted_insert", lambda: _run(lambda t: (t.add(5.0, 5.0), t.add(-1.0, -1.0), t.add(7.0, 7.0), t.keys())[3]) == [-1.0, 0.0, 5.0, 7.0, 10.0]),
    ("bad_init", lambda: (_s(), all([_raises(lambda: KeyframeTrack([], [])), _raises(lambda: KeyframeTrack([0.0, 1.0], [0.0])), _raises(lambda: KeyframeTrack([0.0, 0.0], [1.0, 2.0])), _raises(lambda: KeyframeTrack([1.0, 0.0], [1.0, 2.0])), _raises(lambda: KeyframeTrack([math.nan], [1.0]))]))[1]),
    ("bad_key", lambda: (lambda t: all([_raises(lambda: t.sample(math.nan)), _raises(lambda: t.sample(math.inf)), _raises(lambda: t.sample(True)), _raises(lambda: t.add(math.nan, 1.0))]))(_s())),
    ("perf_200k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
