import sys
import pokebase as pb
import pyperclip
from math import floor

stat_map = {'hp': 0, 'atk': 1, 'def': 2, 'spatk': 3, 'spdef': 4, 'speed': 5}

def get_stats(pk: str, stat: str) -> dict[str, int]:
    try:
        base_stat: int = pb.pokemon(pk).stats[stat_map[stat]].base_stat
        stat_neutral: int = floor(((2 * base_stat + 31) * 50) / 100) + 5
        stat_min: int = floor(stat_neutral * 0.9)
        stat_max: int = floor((floor(((2 * base_stat + 31 + floor(252/4)) * 50) / 100) + 5) * 1.1)
        stat_max_neutral_nature = floor(((2 * base_stat + 31 + floor(252/4)) * 50) / 100) + 5
        stat_max_neutral_nature_scarf = floor(stat_max_neutral_nature * 1.5)
        stat_max_scarf = floor(stat_max * 1.5)
        stats = {'base': base_stat, 'neutral': stat_neutral, 'min': stat_min, 'max': stat_max, 'max_neutral': stat_max_neutral_nature, 'max_scarf': stat_max_scarf, 'max_neutral_scarf': stat_max_neutral_nature_scarf}
        return stats
    except AttributeError:
        return {'base': 0, 'neutral': 0, 'min': 0, 'max': 0, 'max_neutral': 0, 'max_scarf': 0, 'max_neutral_scarf': 0}

def print_stats(stats: dict[str, int]):
    print(f"base: {stats['base']}, max: {stats['max']}, neutral: {stats['neutral']}, min: {stats['min']}")

def copy_stats(stats: dict[str, int]):
    pyperclip.copy(f" | {stats['max']} | {stats['neutral']} | {stats['min']}")

if __name__ == "__main__":
    stats = get_stats(sys.argv[1], 'speed')
    print_stats(stats)
