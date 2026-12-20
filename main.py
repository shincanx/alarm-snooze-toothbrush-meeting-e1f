"""One-line alarm-clock text sent after the fifth snooze.

The joke lands on a concrete morning detail: the toothbrush, already
up and dressed for the day, has begun the 9 a.m. meeting alone.
"""
import os

ALARM_TEXT = "Fifth snooze logged. Your toothbrush has started the 9 a.m. meeting without you."


def write_entry():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ALARM_TEXT + '\n')


if __name__ == '__main__':
    write_entry()
