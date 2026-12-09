"""How long does `x in container` take? A list vs a set, on growing sizes."""
import timeit

print(f"{'size':>10} | {'list':>11} | {'set':>7} | {'set is faster by':>16}")
print("-" * 54)
for n in [1_000, 10_000, 100_000, 1_000_000]:
    data_list = list(range(n))
    data_set = set(data_list)
    missing = -1                     # worst case: the value is not there
    env = {"data_list": data_list, "data_set": data_set, "missing": missing}
    t_list = min(timeit.repeat("missing in data_list", globals=env, number=200, repeat=7)) / 200
    t_set = min(timeit.repeat("missing in data_set", globals=env, number=200_000, repeat=7)) / 200_000
    print(f"{n:>10,} | {t_list * 1e6:>8.1f} µs | {t_set * 1e9:>4.0f} ns | {t_list / t_set:>15,.0f}x")
