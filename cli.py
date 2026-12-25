import argparse
import db

parser = argparse.ArgumentParser(description = "CLI")
subparsers = parser.add_subparsers(dest="command", required=True)

add_parser = subparsers.add_parser("add")
add_parser.add_argument("--name", required=True)
add_parser.add_argument("--notes")
add_parser.add_argument("--artist", required=True)
add_parser.add_argument("--bpm", required=True, type=float)
add_parser.add_argument("--genre", required=True)
add_parser.add_argument("--camelot_key", required=True)

list_parser = subparsers.add_parser("list")
args = parser.parse_args()
db.init_db()

if args.command == "add":
    db.add_track(args.name, args.artist, args.bpm, args.camelot_key, args.genre, args.notes)
elif args.command == "list":
    tracks = db.list_tracks()
    if len(tracks) == 0:
        print("No tracks found.")
    else:
        for track in tracks:
            print(f"- {track['name']} by {track['artist']}, bpm: {track['bpm']}, key: {track['camelot_key']}, genre: {track['genre']}") 