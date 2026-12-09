"""Regenerate the checked-in parser with the matching ANTLR release."""
import argparse
from pathlib import Path
import subprocess


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jar', type=Path, required=True,
                        help='Path to antlr-4.13.2-complete.jar')
    args = parser.parse_args()
    subprocess.run(
        ['java', '-jar', str(args.jar.resolve()), 'TypstGrammar.g4', '-o', 'gen'],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
    )
