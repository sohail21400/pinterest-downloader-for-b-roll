# Pinterest Downloader App - Architecture Document

## Overview

This document outlines the architecture for a Pinterest image and video downloader app. The app uses the Pinterest-DL library (https://github.com/sean1832/pinterest-dl) to download all images and videos from a given Pinterest board URL, organizing them into structured folders for use as B-roll footage in content creation. The app is designed for educational purposes only and emphasizes responsible use.

## Purpose and Scope

- **Primary Function**: Download all available images and videos from a specified Pinterest board.
- **Organization**: Downloads are organized into folders named after the board, with subfolders for images and videos.
- **Deduplication**: Check for existing files before downloading to avoid duplicates.
- **Use Case**: Educational content creation, specifically for gathering B-roll footage.
- **Limitations**: Strictly for educational purposes; users must comply with Pinterest's terms of service.

## System Requirements

- **Python Version**: 3.10 or newer
- **Operating System**: Cross-platform (Windows, macOS, Linux)
- **Browser**: Optional Chrome or Firefox (for browser-based scraping mode)
- **Additional Tools**: yt-dlp installed (required for video downloads)
- **Network**: Stable internet connection for downloading media
- **Storage**: Sufficient disk space based on expected media volume

## Dependencies

- **Core Library**: `pinterest-dl` (install via `pip install pinterest-dl`)
- **Standard Libraries**: `os`, `sys`, `re`, `urllib.parse`, `json` (built-in Python)
- **Optional**: `selenium` (if using browser mode for private boards)
- **Video Downloads**: `yt-dlp` (for downloading videos)

## Folder Structure Design

The app will create a base `downloads/` directory in the project root. For each board, a subdirectory is created using the board name extracted from the URL. Within each board folder:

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

- **Board Name Extraction**: From URL like `https://www.pinterest.com/username/board-name/`, extract `board-name`.
- **File Naming**: Use Pinterest pin IDs or original filenames provided by the library.
- **Sanitization**: Handle special characters in board names by replacing with underscores or removing invalid characters.

## Core Components

1. **Main Script (`main.py`)**: Entry point that orchestrates the entire download process.
2. **URL Validator**: Validates the input URL format and ensures it's a valid Pinterest board URL.
3. **Board Name Extractor**: Parses the URL to extract a clean board name for folder creation.
4. **Media Scraper**: Uses PinterestDL to fetch the list of all media (images and videos) from the board.
5. **File Existence Checker**: Before downloading, checks if the target file already exists in the appropriate folder.
6. **Media Downloader**: Downloads individual media files using PinterestDL's download functionality.
7. **Folder Manager**: Creates necessary directories if they don't exist.
8. **Error Handler**: Manages exceptions like network errors, invalid URLs, or file system issues.
9. **Progress Reporter**: Provides user feedback on download progress and completion status.

## Workflow Sequence

```mermaid
sequenceDiagram
    participant User
    participant App
    participant PinterestDL
    participant FileSystem

    User->>App: Provide Pinterest board URL
    App->>App: Validate URL format
    App->>App: Extract board name from URL
    App->>App: Create board folder structure
    App->>PinterestDL: Scrape all media from board URL
    PinterestDL-->>App: Return list of media objects
    loop For each media in list
        App->>App: Determine media type (image/video)
        App->>App: Generate target file path
        App->>FileSystem: Check if target file exists
        alt File exists
            App->>User: Log skip message
        else
            App->>PinterestDL: Download media to target path
            PinterestDL-->>FileSystem: Save file
            App->>User: Log download success
        end
    end
    App->>User: Report total downloaded, skipped, and any errors
```

## Implementation Details

### PinterestDL Integration

- Use `PinterestDL.with_api()` for the default API-based scraping (faster and more reliable).
- Configure with appropriate timeouts, delays, and limits.
- Enable `download_streams=True` to download videos.
- Handle both public and private boards (with cookies if needed).

### File Management

- Use `os.path.exists()` to check file existence.
- Use `os.makedirs()` to create directories recursively.
- Handle file naming conflicts by appending numbers or using unique identifiers.

### Error Handling

- **Invalid URL**: Prompt user to provide a valid Pinterest board URL.
- **Network Issues**: Retry downloads with exponential backoff.
- **Private Board**: Inform user about cookie requirements for private content.
- **File System Errors**: Handle permission issues or disk space problems.
- **Rate Limiting**: Respect Pinterest's rate limits to avoid bans.

### Configuration

- Allow configurable download limits, timeouts, and output directories.
- Support for cookies file for private boards.
- Option to save metadata (alt text, captions) alongside media files.

## Edge Cases and Considerations

1. **Empty Board**: Handle boards with no media gracefully.
2. **Large Boards**: Implement progress bars and resumable downloads for large collections.
3. **Special Characters**: Sanitize board names and file names to avoid file system issues.
4. **Mixed Media Types**: Correctly categorize and place images vs. videos.
5. **Duplicate Pins**: Handle pins that appear multiple times in a board.
6. **Video Formats**: Ensure yt-dlp is available for video processing.
7. **International Characters**: Handle Unicode in board names and file names.
8. **Interrupted Downloads**: Provide mechanism to resume partial downloads.
9. **Pinterest API Changes**: Design with flexibility to adapt to library updates.
10. **Legal Compliance**: Include disclaimers about educational use and terms compliance.

## Security and Ethical Considerations

- **Educational Use Only**: Clearly state the app's purpose and limitations.
- **Terms Compliance**: Users must adhere to Pinterest's Terms of Service.
- **Data Privacy**: No collection of user data beyond necessary for downloads.
- **Responsible Scraping**: Implement delays and respect rate limits.
- **No Commercial Use**: Prohibit use for commercial content creation without proper licensing.

## Performance Considerations

- **Asynchronous Downloads**: Use threading or asyncio for concurrent downloads.
- **Memory Management**: Process media in batches to avoid memory issues.
- **Disk I/O**: Optimize file writing to prevent bottlenecks.
- **Network Efficiency**: Use appropriate chunk sizes for downloads.

## Testing Strategy

- Unit tests for individual components (validation, extraction, etc.)
- Integration tests with mock PinterestDL responses
- End-to-end tests with sample boards
- Error scenario testing (network failures, invalid inputs)


## Conclusion

This architecture provides a solid foundation for building a reliable Pinterest downloader app focused on educational content creation. The design emphasizes modularity, error handling, and ethical use while leveraging the capabilities of the PinterestDL library. The structured approach ensures maintainable code and room for future enhancements.