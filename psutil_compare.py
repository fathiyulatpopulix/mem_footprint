import psutil, os

process = psutil.Process(os.getpid())


def mem():
    return process.memory_info().rss / (1024 * 1024)


mem_list = []
mem_list.append(mem())
print(f"Before import: {mem_list[-1]:.2f} MB")

import openai

mem_list.append(mem())
print(
    f"After openai import: {mem_list[-1]:.2f} MB (+{mem_list[-1]-mem_list[-2]:.1f} MB)"
)

import dspy

mem_list.append(mem())
print(f"After dspy import: {mem_list[-1]:.2f} MB (+{mem_list[-1]-mem_list[-2]:.1f} MB)")

# Output
# Before import: 17.50 MB
# After openai import: 54.30 MB (+36.8 MB)
# After dspy import: 187.76 MB (+133.5 MB)
