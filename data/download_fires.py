"""Download the yearly NASA FIRMS active fire CSV files for Bulgaria.

Run from the project root:  python data/download_fires.py
Files that are already downloaded are skipped.
"""

from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

BASE_URL = "https://firms.modaps.eosdis.nasa.gov/data/country/viirs-snpp"
YEARS = range(2012, 2026)  # 2012-2025 inclusive
RAW_DIR = Path(__file__).resolve().parent / "raw"


def download_year(year: int) -> bool:
    """Download the file for one year. Return True if it is available at the end."""
    name = f"viirs-snpp_{year}_Bulgaria.csv"
    target = RAW_DIR / name
    if target.exists():
        print(f"{year}: already downloaded")
        return True

    try:
        with urlopen(f"{BASE_URL}/{year}/{name}", timeout=60) as response:
            content = response.read()
    except (URLError, TimeoutError) as error:
        print(f"{year}: download failed ({error})")
        return False

    # On a problem the server may return an HTML page instead of CSV.
    if not content.startswith(b"latitude,longitude"):
        print(f"{year}: the response is not the expected CSV file")
        return False

    target.write_bytes(content)
    rows = len(content.splitlines()) - 1  # without the header row
    print(f"{year}: {rows} detections")
    return True


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    results = [download_year(year) for year in YEARS]
    print(f"Done: {sum(results)} of {len(results)} files")


if __name__ == "__main__":
    main()
