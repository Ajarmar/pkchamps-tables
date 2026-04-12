from math import floor
import string
import re
import sys
from pathlib import Path
import pkstats

def read_and_update_table_from_file(path: Path):
    with path.open() as f:
        for pk_line in f:
            pk_line = pk_line.strip()
            pk_line_match = re.match(r'^([^\|]*)\s+\|\s+([0-9]+)\s\|.*$', pk_line)
            if pk_line_match:
                pk_name = pk_line_match.group(1)
                base_stat = int(pk_line_match.group(2))
                stat_neutral = floor(((2 * base_stat + 31) * 50) / 100) + 5
                stat_min = floor(stat_neutral * 0.9)
                stat_max = floor((floor(((2 * base_stat + 31 + floor(252/4)) * 50) / 100) + 5) * 1.1)
                stat_max_neutral_nature = floor(((2 * base_stat + 31 + floor(252/4)) * 50) / 100) + 5
                if pk_name.find('(Mega') == -1:
                    stat_max_neutral_nature_scarf = floor(stat_max_neutral_nature * 1.5)
                    stat_max_scarf = floor(stat_max * 1.5)
                else:
                    stat_max_neutral_nature_scarf = "N/A"
                    stat_max_scarf = "N/A"
    
                print(f'{pk_name} | {base_stat} | {stat_max} | {stat_max_neutral_nature} | {stat_neutral} | {stat_min} | {stat_max_scarf} | {stat_max_neutral_nature_scarf}')

if __name__ == "__main__":
    path = Path(sys.argv[1])
    read_and_update_table_from_file(path)
