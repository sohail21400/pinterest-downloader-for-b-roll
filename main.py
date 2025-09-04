#!/usr/bin/env python3
"""
Pinterest Downloader App

This script downloads all images and videos from a specified Pinterest board URL,
organizing them into structured folders for use as B-roll footage in content creation.
Designed for educational purposes only.
"""

import os
import sys
import re
import argparse
import urllib.parse
import requests
import subprocess
from typing import Dict, List, Tuple, Optional, Union
from pinterest_dl import PinterestDL


class PinterestDownloader:
    """Main class for downloading Pinterest board content."""

    def __init__(self, output_dir: str = "downloads"):
        """Initialize the downloader with output directory.

        Args:
            output_dir: Base directory for downloads (default: 'downloads')
        """
        self.output_dir = output_dir
        # Ensure base output directory exists
        os.makedirs(self.output_dir, exist_ok=True)

    def validate_url(self, url: str) -> str:
        """Validate if the provided URL is a valid Pinterest URL and expand shortened URLs.

        Args:
            url: Pinterest URL to validate

        Returns:
            str: Expanded Pinterest URL if valid, empty string otherwise
        """
        # Check if URL is from Pinterest
        pinterest_pattern = r'^https?://(?:www\.)?(?:pinterest\.[a-z]{2,3}|pin\.it)/'
        if not re.match(pinterest_pattern, url):
            return ""
            
        # Expand shortened URLs (pin.it)
        if 'pin.it' in url:
            try:
                response = requests.head(url, allow_redirects=True)
                if response.status_code == 200:
                    return response.url
            except Exception as e:
                print(f"Error expanding shortened URL: {e}")
                return ""
        
        return url

    def extract_board_name(self, url: str) -> str:
        """Extract a clean board name from the Pinterest URL.

        Args:
            url: Pinterest board URL

        Returns:
            str: Sanitized board name for folder creation
        """
        # Parse the URL
        parsed_url = urllib.parse.urlparse(url)
        path = parsed_url.path.strip('/')
        
        # Handle shortened URLs (pin.it)
        if 'pin.it' in parsed_url.netloc:
            # For shortened URLs, we'll use the last part of the path as an identifier
            board_name = f"pinterest_board_{path.split('/')[-1]}"
        else:
            # For regular URLs, extract the board name from the path
            path_parts = path.split('/')
            # The board name is typically the last part of the path for board URLs
            if len(path_parts) >= 2:
                board_name = path_parts[-1]
            else:
                # Fallback if we can't determine the board name
                board_name = f"pinterest_board_{path.replace('/', '_')}"
        
        # Sanitize the board name for file system use
        board_name = re.sub(r'[\\/:*?"<>|]', '_', board_name)
        return board_name

    def create_folder_structure(self, board_name: str) -> Dict[str, str]:
        """Create the folder structure for downloads.

        Args:
            board_name: Name of the Pinterest board

        Returns:
            Dict with paths for 'board', 'images', and 'videos'
        """
        board_dir = os.path.join(self.output_dir, board_name)
        images_dir = os.path.join(board_dir, "images")
        videos_dir = os.path.join(board_dir, "videos")
        
        # Create directories
        os.makedirs(board_dir, exist_ok=True)
        os.makedirs(images_dir, exist_ok=True)
        os.makedirs(videos_dir, exist_ok=True)
        
        return {
            "board": board_dir,
            "images": images_dir,
            "videos": videos_dir
        }

    def file_exists(self, file_path: str) -> bool:
        """Check if a file already exists.

        Args:
            file_path: Path to the file to check

        Returns:
            bool: True if file exists, False otherwise
        """
        return os.path.exists(file_path)

    def generate_filename(self, media_url: str, pin_id: str, is_video: bool = False) -> str:
        """Generate a filename for the media based on pin ID and URL.

        Args:
            media_url: URL of the media
            pin_id: Pinterest pin ID
            is_video: Whether the media is a video

        Returns:
            str: Generated filename with appropriate extension
        """
        # Extract extension from URL or use default
        url_path = urllib.parse.urlparse(media_url).path
        _, ext = os.path.splitext(url_path)
        
        # If no extension or invalid, assign default based on media type
        if not ext or ext == '.':
            ext = '.mp4' if is_video else '.jpg'
        
        # Create filename using pin ID and extension
        return f"{pin_id}{ext}"

    def scrape_and_download(self, url: str, max_pins: int = 100, cookies_file: Optional[str] = None) -> Tuple[int, int, int]:
        """Scrape and download all media from a Pinterest board.

        Args:
            url: Pinterest board URL
            max_pins: Maximum number of pins to download
            cookies_file: Path to cookies file for private boards

        Returns:
            Tuple of (downloaded_count, skipped_count, error_count)
        """
        expanded_url = self.validate_url(url)
        if not expanded_url:
            print(f"Error: Invalid Pinterest URL: {url}")
            return (0, 0, 1)
            
        # Use the expanded URL for further processing
        url = expanded_url
        
        # Extract board name from the original URL
        board_name = self.extract_board_name(url)
        folders = self.create_folder_structure(board_name)
        
        print(f"\nProcessing board: {board_name}")
        print(f"Saving to: {folders['board']}")
        
        # Initialize counters
        downloaded = 0
        skipped = 0
        errors = 0
        
        try:
            # Initialize PinterestDL with API mode
            if cookies_file and os.path.exists(cookies_file):
                print(f"Using cookies file: {cookies_file}")
                pinterest = PinterestDL.with_api(cookies_file=cookies_file)
            else:
                pinterest = PinterestDL.with_api()
            
            # Scrape media from the URL
            # Remove query parameters from the URL before scraping
            parsed_url = urllib.parse.urlparse(url)
            clean_url = parsed_url._replace(query=None).geturl()
            print(f"Scraping media from: {clean_url}")
            media_list = pinterest.scrape(clean_url, num=max_pins)
            
            if not media_list:
                print("No media found in the board.")
                return (0, 0, 0)
            
            print(f"Found {len(media_list)} media items. Starting download...")
            
            images_to_download = []
            videos_to_download = []

            # Process each media item
            for i, media_obj in enumerate(media_list, 1):
                try:
                    # Get media details
                    media_url = media_obj.src
                    if not media_url:
                        print(f"Error processing {i}/{len(media_list)}: Media URL not found.")
                        errors += 1
                        continue

                    pin_id = media_obj.id or f"unknown_{i}"
                    is_video = media_obj.video_stream is not None
                    
                    # Generate filename and target path
                    filename = self.generate_filename(media_url, pin_id, is_video=is_video)
                    target_dir = folders['videos'] if is_video else folders['images']
                    target_path = os.path.join(target_dir, filename)
                    
                    # Check if file already exists
                    if self.file_exists(target_path):
                        media_type = "video" if is_video else "image"
                        print(f"Skipping {media_type} {i}/{len(media_list)}: {filename} (already exists)")
                        skipped += 1
                        continue
                    
                    if is_video:
                        videos_to_download.append(media_obj)
                    else:
                        images_to_download.append(media_obj)
                    
                except Exception as e:
                    print(f"Error processing {i}/{len(media_list)}: {str(e)}")
                    errors += 1

            if images_to_download:
                print(f"\nDownloading {len(images_to_download)} images...")
                try:
                    pinterest.download_media(images_to_download, output_dir=folders['images'], download_streams=False)
                    downloaded += len(images_to_download)
                except Exception as e:
                    print(f"Error downloading images: {str(e)}")
                    errors += len(images_to_download)

            if videos_to_download:
                print(f"\nDownloading {len(videos_to_download)} videos using yt-dlp...")
                # Determine the path to yt-dlp executable within the venv
                # sys.executable is the path to the python interpreter in the venv
                yt_dlp_path = os.path.join(os.path.dirname(sys.executable), "yt-dlp")

                for video_obj in videos_to_download:
                    try:
                        video_url = None
                        if video_obj.video_stream and hasattr(video_obj.video_stream, 'url'):
                            video_url = video_obj.video_stream.url
                        elif video_obj.src and (video_obj.src.endswith('.mp4') or video_obj.src.endswith('.m3u8')):
                            video_url = video_obj.src
                        
                        if not video_url:
                            print(f"  Warning: Could not determine video URL for pin {pin_id}. Skipping.")
                            errors += 1
                            continue
                        pin_id = video_obj.id or "unknown_video"
                        # Construct the yt-dlp output filename to ensure it's just .mp4
                        output_filename = f"{pin_id}.mp4"
                        full_output_path = os.path.join(folders['videos'], output_filename)

                        # Ensure the target directory exists (redundant with create_folder_structure, but safe)
                        os.makedirs(folders['videos'], exist_ok=True)

                        command = [yt_dlp_path, "-o", full_output_path, "--remux-video", "mp4", video_url]

                        print(f"  Downloading {output_filename}...")
                        # Execute yt-dlp command
                        result = subprocess.run(command, capture_output=True, text=True, check=True)
                        print(result.stdout)
                        if result.stderr:
                            print(f"  yt-dlp stderr: {result.stderr}")
                        downloaded += 1
                    except subprocess.CalledProcessError as e:
                        print(f"  Error downloading video {filename} with yt-dlp: {e}")
                        print(f"  yt-dlp stdout: {e.stdout}")
                        print(f"  yt-dlp stderr: {e.stderr}")
                        errors += 1
                    except Exception as e:
                        print(f"  Unexpected error processing video {filename}: {str(e)}")
                        errors += 1
            
        except Exception as e:
            print(f"Error scraping board: {str(e)}")
            errors += 1
        
        return (downloaded, skipped, errors)


def main():
    """Main function to parse arguments and execute the downloader."""
    parser = argparse.ArgumentParser(description="Download images and videos from Pinterest boards")
    parser.add_argument("url", help="Pinterest board URL to download from")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory (default: downloads)")
    parser.add_argument("-n", "--num", type=int, default=100, help="Maximum number of pins to download (default: 100)")
    parser.add_argument("-c", "--cookies", help="Path to cookies file for private boards")
    
    args = parser.parse_args()
    
    # Initialize and run the downloader
    downloader = PinterestDownloader(output_dir=args.output)
    downloaded, skipped, errors = downloader.scrape_and_download(
        url=args.url,
        max_pins=args.num,
        cookies_file=args.cookies
    )
    
    # Print summary
    print("\nDownload Summary:")
    print(f"  Downloaded: {downloaded}")
    print(f"  Skipped: {skipped}")
    print(f"  Errors: {errors}")
    print(f"  Total processed: {downloaded + skipped + errors}")


if __name__ == "__main__":
    main()
