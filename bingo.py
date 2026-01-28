#!/usr/bin/env python3
"""Bingo card generator - creates printable HTML bingo cards from a word list."""

import argparse
import random
import sys
from pathlib import Path


def load_words(filepath: str) -> list[str]:
    """Read words from a text file, one word/phrase per line."""
    path = Path(filepath)
    if not path.exists():
        print(f"Error: File '{filepath}' not found.", file=sys.stderr)
        sys.exit(1)

    words = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip()
            if word:
                words.append(word)

    unique_words = list(dict.fromkeys(words))  # Preserve order, remove duplicates

    if len(unique_words) < 24:
        print(f"Error: Need at least 24 unique words, but only found {len(unique_words)}.",
              file=sys.stderr)
        sys.exit(1)

    return unique_words


def generate_card(words: list[str]) -> list[list[str]]:
    """Generate a single 5x5 bingo card with FREE in the center."""
    selected = random.sample(words, 24)

    card = []
    word_index = 0
    for row in range(5):
        card_row = []
        for col in range(5):
            if row == 2 and col == 2:
                card_row.append("FREE")
            else:
                card_row.append(selected[word_index])
                word_index += 1
        card.append(card_row)

    return card


def generate_html(cards: list[list[list[str]]]) -> str:
    """Convert cards to styled HTML."""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bingo Cards</title>
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background: #f5f5f5;
        }

        .card {
            background: white;
            border: 3px solid #333;
            margin: 0 auto 40px auto;
            max-width: 500px;
            page-break-inside: avoid;
        }

        .card-title {
            text-align: center;
            font-size: 2em;
            font-weight: bold;
            padding: 10px;
            background: #333;
            color: white;
            letter-spacing: 0.3em;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
        }

        .cell {
            border: 1px solid #333;
            aspect-ratio: 1;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 5px;
            font-size: 0.9em;
            word-break: break-word;
            overflow: hidden;
        }

        .cell.free {
            background: #f0f0f0;
            font-weight: bold;
            font-size: 1.2em;
        }

        @media print {
            body {
                background: white;
                padding: 0;
            }

            .card {
                margin-bottom: 20px;
                page-break-inside: avoid;
            }
        }
    </style>
</head>
<body>
"""

    for i, card in enumerate(cards, 1):
        html += f'    <div class="card">\n'
        html += f'        <div class="card-title">BINGO</div>\n'
        html += f'        <div class="grid">\n'

        for row in card:
            for cell in row:
                cell_class = "cell free" if cell == "FREE" else "cell"
                escaped_cell = cell.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                html += f'            <div class="{cell_class}">{escaped_cell}</div>\n'

        html += f'        </div>\n'
        html += f'    </div>\n'

    html += """</body>
</html>
"""
    return html


def main():
    """Handle command line arguments and orchestrate card generation."""
    parser = argparse.ArgumentParser(
        description="Generate bingo cards from a word list.",
        epilog="Example: python bingo.py words.txt 4"
    )
    parser.add_argument("wordfile", help="Text file with one word/phrase per line")
    parser.add_argument("count", nargs="?", type=int, default=1,
                        help="Number of cards to generate (default: 1)")
    parser.add_argument("-o", "--output", default="bingo_cards.html",
                        help="Output HTML file (default: bingo_cards.html)")

    args = parser.parse_args()

    if args.count < 1:
        print("Error: Card count must be at least 1.", file=sys.stderr)
        sys.exit(1)

    words = load_words(args.wordfile)

    cards = [generate_card(words) for _ in range(args.count)]

    html = generate_html(cards)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Generated {args.count} bingo card(s) in '{args.output}'")


if __name__ == "__main__":
    main()
