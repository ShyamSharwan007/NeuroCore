"""Forward operations on CPU arrays."""

import numpy as np


class Tensor:
    """Own a writable float64 copy. Each operation returns independent storage."""

    # Let reflected operators handle NumPy scalars and arrays on the left.
    __array_priority__ = 1000

    def __init__(self, data):
        self._data = self._values(data).copy()

    @staticmethod
    def _values(value):
        if isinstance(value, Tensor):
            return value.data
        return np.asarray(value, dtype=np.float64)

    @property
    def data(self):
        """The live array. Editing its elements changes this tensor."""
        return self._data

    @property
    def shape(self):
        return self.data.shape

    @property
    def ndim(self):
        return self.data.ndim

    @property
    def dtype(self):
        return self.data.dtype

    def __repr__(self):
        return f"Tensor({self.data!r}, shape={self.shape}, dtype={self.dtype})"

    def __add__(self, other):
        return Tensor(self.data + self._values(other))

    __radd__ = __add__

    def __sub__(self, other):
        return Tensor(self.data - self._values(other))

    def __rsub__(self, other):
        return Tensor(self._values(other) - self.data)

    def __mul__(self, other):
        return Tensor(self.data * self._values(other))

    __rmul__ = __mul__

    def __truediv__(self, other):
        return Tensor(self.data / self._values(other))

    def __rtruediv__(self, other):
        return Tensor(self._values(other) / self.data)

    def __neg__(self):
        return Tensor(-self.data)

    def __matmul__(self, other):
        right = self._values(other)
        if self.ndim < 2 or right.ndim < 2:
            raise ValueError("Matrix multiplication requires rank >= 2 for both operands")
        return Tensor(self.data @ right)

    def __rmatmul__(self, other):
        return Tensor(other) @ self
