# Token Radar CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, **standard‑library‑only** Python tool that shows upcoming cryptocurrency token launches.

## Features
- Works out‑of‑the‑box with a built‑in sample dataset.
- Optionally load your own CSV file (`name,symbol,launch_date`).
- Displays launches sorted by date, filtering out past events.
- No external dependencies – just Python 3.8+.

## Installation
```bash
# Clone the repository (replace <owner>/<repo> with the actual URL)
git clone https://github.com/<owner>/<repo>.git
cd <repo>
```

Make the script executable (optional):
```bash
chmod +x main.py
```

## Usage
```bash
# Use the built‑in sample data
python3 main.py

# Or provide a CSV file with your own data
python3 main.py --file path/to/launches.csv
```

The CSV must have a header row:
```
name,symbol,launch_date
My Token,MTK,2025-03-01
```
`launch_date` must be in ISO‑8601 format (`YYYY-MM-DD`).

## Example Output
```
Launch Date   Symbol   Name
----------------------------------------
2024-11-30    NGT      NextGen Token
2024-12-15    ETA      Example Token A
2025-01-10    FUT      Future Coin
```

## License
This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---

*Entry for the **make.fun** competition **token‑radar‑01** – Build the best token launch radar.*
