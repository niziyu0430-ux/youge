"""List catalogue records without a dedicated pack in the current runtime bank."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from youge import v04


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=50)
    parser.add_argument('--exclude-reserved', action='store_true', help='Hide games in the current work reservation file')
    args = parser.parse_args()
    if args.limit < 0:
        parser.error('--limit must be non-negative')
    catalogue = json.loads((ROOT / 'config/games.v0.5.0.json').read_text(encoding='utf8'))
    covered = v04.public_game_ids()
    reservation_path = ROOT / 'research/question-design-v0.5/current-work-reservations.json'
    reservations = json.loads(reservation_path.read_text(encoding='utf8')) if reservation_path.exists() else {}
    missing = [
        {'game_id': game['id'], 'title': game.get('display_title', game['title']), 'reserved_for': reservations.get(game['id'])}
        for game in catalogue['games'] if game['id'] not in covered
    ]
    available = [game for game in missing if not (args.exclude_reserved and game['reserved_for'])]
    print(json.dumps({'uncovered_count': len(missing), 'available_after_filter': len(available), 'games': available[:args.limit]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
