# Sessions from Lecture 14

Run in `~/projects/sensors` with Python 3.12 and NumPy 2.6.0 on 30 December 2026. Output is copied from the real run. Timings will differ on your machine.

## Why Python loops are slow

```python
>>> import timeit
>>> import numpy as np
>>> nums = list(range(1_000_000))
>>> arr = np.arange(1_000_000)
>>> timeit.timeit(lambda: [x * 2 for x in nums], number=10) / 10
0.027063347299997532
>>> timeit.timeit(lambda: arr * 2, number=10) / 10
0.0007175014000040392
>>> import sys
>>> sys.getsizeof(nums[1])
28
>>> arr.itemsize, arr.nbytes
(8, 8000000)
```

## Arrays, dtypes and shapes

```python
>>> a = np.array([21.5, 22.0, 23.1])
>>> a.dtype, a.shape
(dtype('float64'), (3,))
>>> np.array([1, 2, 3]).dtype
dtype('int64')
>>> np.array([1, 2, 3.5])
array([1. , 2. , 3.5])
>>> m = np.arange(12).reshape(3, 4)
>>> m
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]])
>>> m.shape, m.ndim, m.size
((3, 4), 2, 12)
>>> m.T.shape
(4, 3)
>>> m.astype(np.float32).dtype
dtype('float32')
>>> np.array([200, 100], dtype=np.uint8) + 100
array([ 44, 200], dtype=uint8)
```

## Broadcasting

```python
>>> temps = np.array([[20.0, 21.0, 22.0, 23.0],
...                   [30.0, 31.0, 32.0, 33.0],
...                   [10.0, 11.0, 12.0, 13.0]])
...
>>> temps.shape
(3, 4)
>>> temps + 1
array([[21., 22., 23., 24.],
       [31., 32., 33., 34.],
       [11., 12., 13., 14.]])
>>> offsets = np.array([0.5, -0.5, 1.0])
>>> temps + offsets
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: operands could not be broadcast together with shapes (3,4) (3,) 
>>> offsets[:, np.newaxis].shape
(3, 1)
>>> temps + offsets[:, np.newaxis]
array([[20.5, 21.5, 22.5, 23.5],
       [29.5, 30.5, 31.5, 32.5],
       [11. , 12. , 13. , 14. ]])
>>> temps - temps.mean(axis=1, keepdims=True)
array([[-1.5, -0.5,  0.5,  1.5],
       [-1.5, -0.5,  0.5,  1.5],
       [-1.5, -0.5,  0.5,  1.5]])
>>> np.arange(3)[:, np.newaxis] * np.arange(4)
array([[0, 0, 0, 0],
       [0, 1, 2, 3],
       [0, 2, 4, 6]])
```

## Boolean masks and fancy indexing

```python
>>> r = np.array([21.3, 19.8, 85.0, 22.4, -40.0, 20.9])
>>> bad = (r > 60) | (r < -20)
>>> bad
array([False, False,  True, False,  True, False])
>>> r[bad]
array([ 85., -40.])
>>> r[~bad]
array([21.3, 19.8, 22.4, 20.9])
>>> bad.sum()
np.int64(2)
>>> np.where(bad, np.nan, r)
array([21.3, 19.8,  nan, 22.4,  nan, 20.9])
>>> (r > 60) and (r < -20)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
>>> r[[0, 2, 4]]
array([ 21.3,  85. , -40. ])
>>> np.argsort(r)[-2:]
array([3, 2])
>>> rng = np.random.default_rng(1)
>>> readings = rng.normal(22, 3, size=1_000_000)
>>> hot = readings > 30
>>> hot.sum()
np.int64(3819)
>>> readings[hot][:3]
array([30.61470201, 31.3001269 , 30.18750112])
>>> timeit.timeit(lambda: readings[readings > 30], number=100) / 100
0.0005667318300004354
>>> timeit.timeit(lambda: [x for x in readings.tolist() if x > 30], number=3) / 3
0.03751794199998434
```

## Aggregations along axes

```python
>>> m
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]])
>>> m.sum()
np.int64(66)
>>> m.sum(axis=0)
array([12, 15, 18, 21])
>>> m.sum(axis=1)
array([ 6, 22, 38])
>>> m.mean(axis=1)
array([1.5, 5.5, 9.5])
>>> m.max(axis=0)
array([ 8,  9, 10, 11])
>>> m.argmax(axis=1)
array([3, 3, 3])
```

## Random numbers with Generator

```python
>>> rng = np.random.default_rng(42)
>>> rng.normal(20, 2, size=4)
array([20.60943416, 17.92003179, 21.50090239, 21.88112943])
>>> rng.normal(20, 2, size=4)
array([16.09792962, 17.39564099, 20.25568081, 19.36751482])
>>> np.random.default_rng(42).normal(20, 2, size=4)
array([20.60943416, 17.92003179, 21.50090239, 21.88112943])
>>> rng.integers(1, 7, size=10)
array([4, 1, 6, 3, 4, 3, 2, 6, 5, 4])
>>> rng.uniform(15, 30, size=(2, 3))
array([[27.3414242 , 21.65121298, 18.40858083],
       [23.31877181, 15.95725884, 27.41446758]])
```

## Exploring the simulated data

```python
>>> import sensors
>>> data = sensors.simulate()
>>> data.shape, data.dtype
((1000, 1000), dtype('float64'))
>>> data[:3, :5].round(2)
array([[23.12, 24.36, 24.77, 25.19, 24.26],
       [28.98, 27.58, 28.46, 29.03, 28.84],
       [24.8 , 25.35, 26.85, 26.6 , 26.44]])
>>> (data == sensors.GLITCH).sum()
np.int64(1037)
>>> data.mean()
np.float64(23.426074593574526)
>>> np.nanmean(np.where(data == sensors.GLITCH, np.nan, data))
np.float64(22.413354241923408)
```

## The project

```console
$ python sensors.py
1,000 sensors x 1,000 readings = 1,000,000 values
same results: True
glitches removed: 1,037
hottest sensor: #483, mean 30.04 C
Python loop: 0.089 s
NumPy:       0.0101 s  (9x faster)
$ python -m timeit -s "import sensors; rows = sensors.simulate().tolist()" "sensors.with_loops(rows)"
5 loops, best of 5: 89.9 msec per loop
$ python -m timeit -s "import sensors; data = sensors.simulate()" "sensors.with_numpy(data)"
50 loops, best of 5: 7.36 msec per loop
```
