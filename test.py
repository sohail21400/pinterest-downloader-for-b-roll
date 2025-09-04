#!/usr/bin/env python3
"""
Test script for Pinterest Downloader

This script tests the Pinterest Downloader with a sample board URL.
"""

import os
import sys
from main import PinterestDownloader


def test_pinterest_downloader():
    """Test the Pinterest Downloader with a sample board URL."""
    # Sample board URL provided in the requirements
    test_url = "https://pin.it/7HPW0lH7X"
    
    # Create a test output directory
    test_output_dir = "test_downloads"
    
    print(f"Testing Pinterest Downloader with URL: {test_url}")
    print(f"Output directory: {test_output_dir}")
    
    # Initialize the downloader with test output directory
    downloader = PinterestDownloader(output_dir=test_output_dir)
    
    # Test scraping and downloading (limited to 5 pins)
    print("\nTesting scraping and downloading (limited to 5 pins)...")
    downloaded, skipped, errors = downloader.scrape_and_download(
        url=test_url,
        max_pins=5
    )
    
    # Print summary
    print("\nTest Download Summary:")
    print(f"  Downloaded: {downloaded}")
    print(f"  Skipped: {skipped}")
    print(f"  Errors: {errors}")
    print(f"  Total processed: {downloaded + skipped + errors}")
    
    # Check if any files were downloaded or skipped
    if downloaded > 0 or skipped > 0:
        print("\n✓ Test passed: Successfully downloaded or skipped files")
        return True
    else:
        print("\n✗ Test failed: No files were downloaded or skipped")
        return False


if __name__ == "__main__":
    success = test_pinterest_downloader()
    sys.exit(0 if success else 1)
