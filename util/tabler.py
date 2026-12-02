import string
import re
import sys
from pathlib import Path
import pkstats

special_names = {
    'tauros-paldea-combat-breed': 'tauros-paldea-combat',
    'tauros-paldea-blaze-breed': 'tauros-paldea-blaze',
    'tauros-paldea-aqua-breed': 'tauros-paldea-aqua',
    'gourgeist-average': 'gourgeist-medium',
    'gourgeist-super': 'gourgeist-jumbo',
    'mimikyu-busted': 'mimikyu',
    'morpeko-full-belly': 'morpeko',
    'maushold-family-of-three': 'maushold',
    'tatsugiri-stretchy': 'tatsugiri',
    'tatsugiri-stretchy-mega': 'tatsugiri-mega'
    }

special_names_caps = {
    'Mr-Rime': 'Mr. Rime',
    'Mr-Mime': 'Mr. Mime'
}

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
        if pk in special_names:
            pk = special_names[pk]
        pk_speed = pk_entry[1]
        if pk.find('-mega') == -1:
            max_neutral_scarf = pk_speed['max_neutral_scarf']
            max_scarf = pk_speed['max_scarf']
        else:
            max_neutral_scarf = "N/A"
            max_scarf = "N/A"
        pk_name = string.capwords(f"{pk}", '-')
        if pk_name in special_names_caps:
            pk_name = special_names_caps[pk_name]
        pk_table_line = pk_name + f" | {pk_speed['base']} | {pk_speed['max']} | {pk_speed['max_neutral']} | {pk_speed['neutral']} | {pk_speed['min']} | {max_scarf} | {max_neutral_scarf}"
        pk_table_line = re.sub(
            r'-Mega(-[XYZ])?',
            r' (Mega\1)', 
            pk_table_line)
        print(pk_table_line)

if __name__ == "__main__":
    path = Path(sys.argv[1])
    speed_table_from_file(path)
