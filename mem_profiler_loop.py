from memory_profiler import profile


@profile
def fn():
    x = [i for i in range(1000000)]
    y = [i**2 for i in range(1000000)]
    print("done")


if __name__ == "__main__":
    fn()

    # Output
    # Line #    Mem usage    Increment  Occurrences   Line Contents
    # =============================================================
    #     4     25.2 MiB     25.2 MiB           1   @profile
    #     5                                         def fn():
    #     6     63.2 MiB     37.9 MiB     1000001       x = [i for i in range(1000000)]
    #     7    101.7 MiB     38.5 MiB     1000001       y = [i**2 for i in range(1000000)]
    #     8    101.7 MiB      0.0 MiB           1       print("done")
