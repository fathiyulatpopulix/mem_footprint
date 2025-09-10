import os, psutil

p = psutil.Process(os.getpid())


def rss_mb():
    return p.memory_info().rss / (1024 * 1024)


rss_list = [rss_mb()]
print(f"start RSS: {rss_list[-1]:.1f} MB")

import openai  # or any lib you want to compare

rss_list.append(rss_mb())
print(
    f"after OpenAI import RSS: {rss_list[-1]:.1f} MB (+{rss_list[-1]-rss_list[-2]:.1f} MB)"
)

import dspy

rss_list.append(rss_mb())
print(
    f"after DSPy import RSS: {rss_list[-1]:.1f} MB (+{rss_list[-1]-rss_list[-2]:.1f} MB)"
)

# Output
# start RSS: 17.5 MB
# after OpenAI import RSS: 54.1 MB (+36.6 MB)
# after DSPy import RSS: 187.2 MB (+133.2 MB)
