"""Folder helpers for a future computer-vision image dataset.

Image scraping and downloading are intentionally not implemented here.
"""

import logging
from pathlib import Path
from typing import Dict, List

logger = logging.getLogger(__name__)


class GoogleImagesDownloader:
    """Create local folders and inspect image files already present."""

    IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}

    def __init__(self, output_dir: str = "downloaded_images"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download_from_bing(
        self,
        query: str,
        count: int = 20,
        person_name: str = None,
    ) -> List[str]:
        """Placeholder: this method does not contact Bing or download files."""
        logger.warning(
            "Bing image collection is not implemented; no files downloaded for %s.",
            query,
        )
        return []

    def download_from_unsplash(
        self,
        query: str,
        count: int = 10,
        person_name: str = None,
    ) -> List[str]:
        """Placeholder: this method does not call the Unsplash API."""
        logger.warning(
            "Unsplash image collection is not implemented; no files downloaded for %s.",
            query,
        )
        return []

    def organize_by_person(self, images_dir: str) -> Dict[str, List[str]]:
        """List image filenames in existing subdirectories."""
        root = Path(images_dir)
        organization = {}
        if not root.exists():
            return organization

        for folder in root.iterdir():
            if folder.is_dir():
                organization[folder.name] = [
                    item.name
                    for item in folder.iterdir()
                    if item.is_file() and item.suffix.lower() in self.IMAGE_SUFFIXES
                ]
        return organization

    def get_dataset_info(self) -> dict:
        """Count image files already present in the output directory."""
        info = {"total_images": 0, "persons": {}, "directory": str(self.output_dir)}
        if not self.output_dir.exists():
            return info

        for folder in self.output_dir.iterdir():
            if folder.is_dir():
                count = sum(
                    1
                    for item in folder.iterdir()
                    if item.is_file() and item.suffix.lower() in self.IMAGE_SUFFIXES
                )
                info["persons"][folder.name] = count
                info["total_images"] += count
        return info


def setup_celebrity_dataset() -> dict:
    """Create empty example folders; no images are fetched."""
    downloader = GoogleImagesDownloader("celebrity_images")
    for name in ("Elon_Musk", "Virat_Kohli", "Amitabh_Bachchan", "Narendra_Modi"):
        (downloader.output_dir / name).mkdir(parents=True, exist_ok=True)
    return downloader.get_dataset_info()


if __name__ == "__main__":
    dataset_info = setup_celebrity_dataset()
    print(dataset_info)
