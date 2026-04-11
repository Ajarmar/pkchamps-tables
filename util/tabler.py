import string
import re
import sys
from pathlib import Path
import pkstats

def speed_table_from_file(path: Path):
    pokemon_list = []
    with path.open() as f:
        for pk in f:
            pk = pk.strip()
            pk_speed = pkstats.get_stats(pk, 'speed')
            pokemon_list.append((pk, pk_speed))
    # Iterate through list with Pokemon sorted by base speed
    for pk_entry in sorted(pokemon_list, key=lambda pk_with_speed: pk_with_speed[1]['base'], reverse=True):
        pk = pk_entry[0]
        pk_speed = pk_entry[1]
        pk_table_line = string.capwords(f"{pk}", '-') + f" | {pk_speed['base']} | {pk_speed['max']} | {pk_speed['neutral']} | {pk_speed['min']}"
        pk_table_line = re.sub(
            r'-Mega(-[XYZ])?',
            r' (Mega\1)', 
            pk_table_line)
        print(pk_table_line)

if __name__ == "__main__":
    path = Path(sys.argv[1])
    speed_table_from_file(path)
