# vector-pool

Run many stateful objects in worker processes and call a method on all of them at once, with numpy arrays in and out.

Use it over `multiprocessing.Pool` when the objects hold state between calls or cannot be pickled (simulators, native handles):
each worker is a fresh interpreter that builds its own objects from a class and constructor arguments, so only the class and the
arguments must be importable and picklable.

```python
# counters.py: the class must live in an importable module (not `__main__`), since each worker imports it.
class Counter:
    def __init__(self, step: float) -> None:
        self.total = 0.0
        self.step = step

    def add(self, times: float) -> float:
        self.total += self.step * times
        return self.total
```

```python
import numpy as np
from vector_pool import SharedMemoryVectorPool
from counters import Counter

with SharedMemoryVectorPool(instances=16, cls=Counter, num_workers=4, step=0.5) as pool:
    totals = pool.call(Counter.add, mask=None, times=np.ones(16))  # shape (16,)
```

- `call(method, mask, **kwargs)`: every keyword argument has one row per instance; the result has one row per instance. Masked-out
  instances are skipped (`nan` in a float result).
- `VectorPool` sends arguments and results through pipes. `SharedMemoryVectorPool` gives each call signature (method, argument names,
  shapes, dtypes) shared buffers the first time it is called; later calls only send a short message.
- Workers exit when the pool is closed (`with`, `close()`) or when the manager process dies.

Originally created for running CPU based MCP controllers for [gaitnet](https://github.com/opsullivan85/gaitnet/tree/gaitnet-3.0).

## Development

```bash
uv run pytest
```
