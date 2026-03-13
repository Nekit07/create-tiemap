# Game Tools: Tilemap Generator & Save Analyzer 🎮

A versatile command-line utility for indie game developers and modders. It includes tools for generating texture atlases (tilemaps) from individual sprites and analyzing game save files (JSON) for territory control statistics.

## Features
* **Tilemap Generator:** Automatically merges multiple `.png` sprites into a single, perfectly aligned texture atlas.
* **Save Analyzer:** Parses JSON game saves to extract and sort territory control data.

## Requirements
Make sure you have Python 3.x installed. Then, install the required dependencies:
```bash
pip install -r requirements.txt

How to Use
This script uses a Command Line Interface (CLI). You can run it directly from your terminal.

1. Generating a Tilemap
Place your sprite images in a directory (e.g., sprites/) and run the following command:

Bash
python main.py --mode tilemap --input ./sprites --output world_atlas.png
2. Analyzing a Game Save
Provide the path to your JSON save file to extract control statistics:

Bash
python main.py --mode analyze --input savegame.json
Need Help?
To see all available commands and arguments at any time, use the help flag:

Bash
python main.py --help