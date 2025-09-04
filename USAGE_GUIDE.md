# Pinterest Downloader - Detailed Usage Guide

This guide provides detailed instructions on how to use the Pinterest Downloader app effectively.

## Table of Contents

1. [Installation](#installation)
2. [Basic Usage](#basic-usage)
3. [Command Line Options](#command-line-options)
4. [Working with Private Boards](#working-with-private-boards)
5. [Understanding the Output](#understanding-the-output)
6. [Advanced Usage](#advanced-usage)
7. [Troubleshooting](#troubleshooting)

## Installation

### Prerequisites

Before installing the Pinterest Downloader, ensure you have:

- Python 3.10 or newer installed
- yt-dlp installed (required for video downloads)

### Step-by-Step Installation

1. **Clone or download the repository**

   ```bash
   git clone https://github.com/yourusername/pinterest-downloader.git
   cd pinterest-downloader
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**

   ```bash
   python main.py --help
   ```

   You should see the help message with available options.

## Basic Usage

The simplest way to use the Pinterest Downloader is to provide a Pinterest board URL:

```bash
python main.py https://www.pinterest.com/username/board-name/
```

This will:
1. Download up to 100 pins (default limit) from the specified board
2. Save them to a `downloads/board-name/` directory
3. Organize media into `images/` and `videos/` subfolders

### Example Output

```
Processing board: summer_inspiration
Saving to: downloads/summer_inspiration
Scraping media from: https://www.pinterest.com/username/summer_inspiration/
Found 45 media items. Starting download...
Downloading image 1/45: pin_123456.jpg
Downloading image 2/45: pin_789012.png
Skipping image 3/45: pin_345678.jpg (already exists)
Downloading video 4/45: pin_901234.mp4
...

Download Summary:
  Downloaded: 42
  Skipped: 3
  Errors: 0
  Total processed: 45
```

## Command Line Options

The Pinterest Downloader supports several command line options to customize its behavior:

```
python main.py [URL] [options]
```

### Available Options

| Option | Description | Default |
|--------|-------------|--------|
| `URL` | Pinterest board URL (required) | - |
| `-o, --output DIRECTORY` | Output directory | `downloads` |
| `-n, --num NUMBER` | Maximum number of pins to download | `100` |
| `-c, --cookies FILE` | Path to cookies file for private boards | None |

### Examples

#### Specify Output Directory

```bash
python main.py https://www.pinterest.com/username/board-name/ --output my_media
```

This will save downloads to `my_media/board-name/` instead of the default `downloads/board-name/`.

#### Limit Number of Downloads

```bash
python main.py https://www.pinterest.com/username/board-name/ --num 50
```

This will download a maximum of 50 pins from the board.

#### Combine Multiple Options

```bash
python main.py https://www.pinterest.com/username/board-name/ --output my_media --num 25
```

This will download a maximum of 25 pins and save them to `my_media/board-name/`.

## Working with Private Boards

To download media from private boards, you need to provide a cookies file that contains your Pinterest login information.

### Generating a Cookies File

1. Use the `pinterest-dl` library's login command:

   ```bash
   pinterest-dl login --output cookies.json
   ```

2. Follow the prompts to log in to your Pinterest account.

3. The cookies will be saved to `cookies.json` (or your specified filename).

### Using the Cookies File

```bash
python main.py https://www.pinterest.com/username/private-board/ --cookies cookies.json
```

This will use your Pinterest login credentials to access the private board.

## Understanding the Output

### Folder Structure

The Pinterest Downloader creates a structured folder hierarchy:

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

### File Naming

Files are named using the Pinterest pin ID to ensure uniqueness:

- Images: `pin_[PIN_ID].jpg` or `pin_[PIN_ID].png`
- Videos: `pin_[PIN_ID].mp4`

### Download Summary

After completion, the app provides a summary of the download process:

- **Downloaded**: Number of files successfully downloaded
- **Skipped**: Number of files that already existed and were skipped
- **Errors**: Number of files that encountered errors during download
- **Total processed**: Total number of pins processed

## Advanced Usage

### Working with Shortened URLs

Pinterest often uses shortened URLs (pin.it). The app can handle these directly:

```bash
python main.py https://pin.it/7HPW0lH7X
```

For shortened URLs, the app will create a folder named `pinterest_board_[IDENTIFIER]` since it cannot extract the actual board name.

### Handling Large Boards

For boards with many pins, you might want to download them in batches:

```bash
# First batch
python main.py https://www.pinterest.com/username/large-board/ --num 100 --output batch1

# Second batch
python main.py https://www.pinterest.com/username/large-board/ --num 100 --output batch2
```

## Troubleshooting

### Common Issues and Solutions

#### Invalid URL Error

**Problem**: `Error: Invalid Pinterest URL: [URL]`

**Solution**: Ensure you're using a valid Pinterest board URL. It should start with `https://www.pinterest.com/` or `https://pin.it/`.

#### No Media Found

**Problem**: `No media found in the board.`

**Solutions**:
- The board might be empty
- The board might be private (use `--cookies` option)
- The URL might not be a board URL (it might be a user profile or a single pin)

#### Video Download Issues

**Problem**: Videos are not downloading correctly

**Solution**: Ensure yt-dlp is installed and available in your environment. You can verify this by running `yt-dlp --version` in your terminal.

#### Rate Limiting

**Problem**: `Error scraping board: Rate limit exceeded`

**Solutions**:
- Reduce the number of pins downloaded at once using the `--num` option
- Wait a while before trying again
- Use cookies with `--cookies` option as authenticated requests have higher rate limits

### Getting Help

If you encounter issues not covered in this guide, please:

1. Check the [GitHub repository](https://github.com/yourusername/pinterest-downloader) for known issues
2. Open a new issue with detailed information about your problem

---

This guide covers the most common usage scenarios for the Pinterest Downloader app. For more information, refer to the README.md file or check the source code documentation.