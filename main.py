import json
import math
import argparse
from pathlib import Path
from PIL import Image


class TilemapGenerator:
    """Handles the creation of a single texture atlas (tilemap) from multiple sprite images."""

    def __init__(self, tile_size: tuple[int, int] = (64, 64)):
        self.tile_size = tile_size

    def generate(self, input_dir: str | Path, output_filename: str = "tilemap.png") -> None:
        input_path = Path(input_dir)

        if not input_path.exists() or not input_path.is_dir():
            print(f"Error: Directory '{input_path}' not found.")
            return

        # Grab all PNG files from the directory
        images = list(input_path.glob("*.png"))
        if not images:
            print(f"No PNG images found in {input_path}.")
            return

        # Calculate grid size to keep it roughly square
        grid_size = math.ceil(math.sqrt(len(images)))
        map_width = grid_size * self.tile_size[0]
        map_height = grid_size * self.tile_size[1]

        # Create a transparent base image
        tilemap = Image.new('RGBA', (map_width, map_height), (0, 0, 0, 0))

        for index, img_path in enumerate(images):
            try:
                with Image.open(img_path) as img:
                    img = img.resize(self.tile_size)

                    # Calculate position
                    x = (index % grid_size) * self.tile_size[0]
                    y = (index // grid_size) * self.tile_size[1]

                    tilemap.paste(img, (x, y))
            except Exception as e:
                print(f"Skipping {img_path.name} due to error: {e}")

        tilemap.save(output_filename)
        print(f"Success! Tilemap saved as {output_filename} ({map_width}x{map_height}px)")


class SaveAnalyzer:
    """Parses JSON game save data to extract territory control stats."""

    def __init__(self, save_filepath: str | Path):
        self.save_filepath = Path(save_filepath)
        self.data = self._load_data()

    def _load_data(self) -> dict:
        if not self.save_filepath.exists():
            print(f"Warning: Save file '{self.save_filepath}' not found.")
            return {}

        try:
            with open(self.save_filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Error: Invalid JSON format. Make sure the save file is not encrypted/binary.")
            return {}

    def get_territory_stats(self) -> dict:
        if not self.data:
            return {}

        control_stats = {}
        # Adjust 'provinces' and 'owner' keys based on the actual game structure
        provinces = self.data.get("provinces", [])

        for province in provinces:
            owner = province.get("owner", "UNOWNED")
            control_stats[owner] = control_stats.get(owner, 0) + 1

        # Sort by territory count (descending)
        return dict(sorted(control_stats.items(), key=lambda x: x[1], reverse=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Game Tools: Tilemap Generator & Save Analyzer")
    parser.add_argument("--mode", choices=["tilemap", "analyze"], help="Choose the tool to run", required=True)
    parser.add_argument("--input", help="Input directory (for tilemap) or save file path (for analyzer)", required=True)
    parser.add_argument("--output", help="Output filename for the tilemap", default="output_atlas.png")

    args = parser.parse_args()

    if args.mode == "tilemap":
        print(f"Starting tilemap generation from '{args.input}'...")
        gen = TilemapGenerator(tile_size=(128, 128))
        gen.generate(input_dir=args.input, output_filename=args.output)

    elif args.mode == "analyze":
        print(f"Analyzing save file: {args.input}...")
        analyzer = SaveAnalyzer(args.input)
        stats = analyzer.get_territory_stats()

        if stats:
            print("\nTerritory Control Stats:")
            for tag, count in stats.items():
                print(f"[{tag}]: {count} provinces")
        else:
            print("No stats could be extracted. Check your JSON structure.")