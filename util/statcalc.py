import pyperclip
import sys
from math import floor

def main(base_stat: int):
    stat_neutral = floor(((2 * base_stat + 31) * 50) / 100) + 5
    stat_min = floor(stat_neutral * 0.9)
    stat_max = floor((floor(((2 * base_stat + 31 + floor(252/4)) * 50) / 100) + 5) * 1.1)
    print(f"max: {stat_max}, neutral: {stat_neutral}, min: {stat_min}")
    pyperclip.copy(f" | {stat_max} | {stat_neutral} | {stat_min}")

if __name__ == "__main__":
    main(int(sys.argv[1]))
