import math
import time

import pytest

import q25_anim_ease_lut
from q25_anim_ease_lut import EasingLUT

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return EasingLUT(4)


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    e = EasingLUT(64)
    for i in range(300000):
        e.eval('quad' if i % 2 else 'smooth', (i % 100) / 100.0)


CASES = [
    ("linear_mid", lambda: _s().eval('linear', 0.5) == 0.5),
    ("quad_point", lambda: _s().eval('quad', 0.25) == 0.0625),
    ("smooth_mid", lambda: _s().eval('smooth', 0.5) == 0.5),
    ("interp", lambda: EasingLUT(2).eval('quad', 0.25) == 0.125),
    ("endpoints", lambda: _run(lambda e: (e.eval('smooth', 0.0), e.eval('smooth', 1.0))) == (0.0, 1.0)),
    ("cache_lazy", lambda: _s().cache_size() == 0),
    ("cache_reuse", lambda: _run(lambda e: (e.eval('quad', 0.5), e.eval('quad', 0.5), e.cache_size())[2]) == 1),
    ("cache_grows", lambda: _run(lambda e: (e.eval('quad', 0.5), e.eval('linear', 0.5), e.cache_size())[2]) == 2),
    ("invalidate", lambda: _run(lambda e: (e.eval('quad', 0.5), e.invalidate('quad'), e.cache_size())[1:]) == (True, 0)),
    ("invalidate_unknown", lambda: _run(lambda e: (e.eval('linear', 0.5), e.invalidate('nope'))[1]) is False),
    ("clear", lambda: _run(lambda e: (e.eval('quad', 0.5), e.clear(), e.cache_size(), e.eval('quad', 0.5))[2:]) == (0, 0.25)),
    ("bad_kind", lambda: (lambda e: _raises(lambda: e.eval('cubic', 0.5)))(EasingLUT(4))),
    ("bad_t", lambda: (lambda e: all([_raises(lambda: e.eval('quad', -0.1)), _raises(lambda: e.eval('quad', 1.1)), _raises(lambda: e.eval('quad', math.nan)), _raises(lambda: e.eval('quad', math.inf)), _raises(lambda: e.eval('quad', True))]))(EasingLUT(4))),
    ("bad_samples", lambda: (_s(), _raises(lambda: EasingLUT(0)), _raises(lambda: EasingLUT(-1)), _raises(lambda: EasingLUT(True)), _raises(lambda: EasingLUT(2.5)))[1:] == (True, True, True, True)),
    ("perf_300k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
