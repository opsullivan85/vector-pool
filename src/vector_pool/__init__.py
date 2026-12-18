"""Vectorized wrappers around stateful, unpicklable objects, one fresh interpreter per worker."""

from vector_pool.pool import SharedMemoryVectorPool, VectorPool

__all__ = ["SharedMemoryVectorPool", "VectorPool"]
