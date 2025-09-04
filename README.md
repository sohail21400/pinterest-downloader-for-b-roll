# Pinterest Downloader App

A tool for downloading all images and videos from Pinterest boards, organizing them into structured folders for use as B-roll footage in content creation. This app is designed for educational purposes only.

## Disclaimer

This app is for educational purposes only. Users must comply with Pinterest's terms of service. The app is not affiliated with Pinterest and is designed to be used responsibly.

## Features

- Download all images and videos from a specified Pinterest board URL
- Organize downloads into structured folders (board name/images and board name/videos)
- Check for existing files before downloading to avoid duplicates
- Support for both public and private boards (with cookies)
- Configurable download limits and output directories

## System Requirements

- Python 3.10 or newer
- Operating System: Cross-platform (Windows, macOS, Linux)
- yt-dlp installed (required for video downloads)
- Stable internet connection

## Installation

1. Clone this repository or download the source code

```bash
git clone https://github.com/yourusername/pinterest-downloader.git
cd pinterest-downloader
```

2. Install the required dependencies

```bash
pip install -r requirements.txt
```

This will install the `pinterest-dl` library and `yt-dlp` (required for video downloads).

## Usage

### Basic Usage

To download media from a Pinterest board:

```bash
python main.py https://www.pinterest.com/username/board-name/
```

Or with a shortened URL:

```bash
python main.py https://pin.it/7HPW0lH7X
```

### Command Line Options

```
python main.py [URL] [options]
```

#### Required Arguments

- `URL`: Pinterest board URL to download from

#### Optional Arguments

- `-o, --output DIRECTORY`: Output directory (default: "downloads")
- `-n, --num NUMBER`: Maximum number of pins to download (default: 100)
- `-c, --cookies FILE`: Path to cookies file for private boards

### Examples

1. Download with default settings:

```bash
python main.py https://www.pinterest.com/username/board-name/
```

2. Specify output directory:

```bash
python main.py https://www.pinterest.com/username/board-name/ --output my_downloads
```

3. Limit the number of pins to download:

```bash
python main.py https://www.pinterest.com/username/board-name/ --num 50
```

4. Access a private board using cookies:

```bash
python main.py https://www.pinterest.com/username/private-board/ --cookies cookies.json
```

## Accessing Private Boards

To access private boards, you need to provide a cookies file. You can generate this file using the `pinterest-dl` library's login command:

```bash
pinterest-dl login --output cookies.json
```

Follow the prompts to log in to your Pinterest account. The cookies will be saved to the specified file, which you can then use with the `--cookies` option.

## Output Structure

The app creates a structured folder hierarchy for downloaded media:

```
downloads/
├── board_name_1/
│   ├── images/
│   │   ├── pin_123456.jpg
│   │   ├── pin_789012.png
│   │   └── ...
│   └── videos/
│       ├── pin_345678.mp4
│       └── ...
└── board_name_2/
    └── ...
```

## Troubleshooting

### Common Issues

1. **Invalid URL Error**: Ensure you're using a valid Pinterest board URL.

2. **No Media Found**: The board might be empty or private. For private boards, use the `--cookies` option.

3. **Video Download Issues**: Make sure yt-dlp is installed and available in your environment.

4. **Rate Limiting**: If you encounter rate limiting, try reducing the number of pins downloaded at once or add delays between requests.

### Error Messages

- "Error: Invalid Pinterest URL": The provided URL is not a valid Pinterest URL.
- "No media found in the board": The board is empty or the app couldn't access its content.
- "Error scraping board": There was an issue accessing the Pinterest board.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [pinterest-dl](https://github.com/sean1832/pinterest-dl) - The underlying library used for Pinterest scraping

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.