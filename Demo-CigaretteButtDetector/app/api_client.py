"""
Edge Impulse API Client for Cigarette Butt Detection.
"""

import os
import requests
from typing import Dict, List, Optional, Tuple
from dotenv import load_dotenv

load_dotenv()

class EdgeImpulseAPIClient:
    """
    Client for interacting with Edge Impulse API.
    """

    BASE_URL = "https://studio.edgeimpulse.com/v1/api"

    def __init__(self):
        self.project_id = os.getenv('EDGE_IMPULSE_PROJECT_ID')
        self.api_key = os.getenv('EDGE_IMPULSE_API_KEY')

        if not self.project_id or not self.api_key:
            raise ValueError("EDGE_IMPULSE_PROJECT_ID and EDGE_IMPULSE_API_KEY must be set in environment variables")

    def classify_image(self, image_file) -> Dict:
        """
        Classify an image using the Edge Impulse model.

        Args:
            image_file: File-like object containing the image.

        Returns:
            Dict: API response containing classification results.
        """
        url = f"{self.BASE_URL}/{self.project_id}/classify/image"

        headers = {
            'x-api-key': self.api_key
        }

        files = {
            'image': (image_file.name, image_file, image_file.type)
        }

        try:
            response = requests.post(url, headers=headers, files=files)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_project_info(self) -> Dict:
        """
        Get project information.

        Returns:
            Dict: Project details.
        """
        url = f"{self.BASE_URL}/{self.project_id}"

        headers = {
            'x-api-key': self.api_key
        }

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_data_summary(self) -> Dict:
        """
        Get data summary for the project.

        Returns:
            Dict: Data summary.
        """
        url = f"{self.BASE_URL}/{self.project_id}/data-summary"

        headers = {
            'x-api-key': self.api_key
        }

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_impulse_info(self) -> Dict:
        """
        Get impulse information for the project.

        Returns:
            Dict: Impulse details.
        """
        url = f"{self.BASE_URL}/{self.project_id}/impulse"

        headers = {
            'x-api-key': self.api_key
        }

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_impulse_info(self) -> Dict:
        """
        Get impulse information for the project.

        Returns:
            Dict: Impulse details.
        """
        url = f"{self.BASE_URL}/{self.project_id}/impulse"

        headers = {
            'x-api-key': self.api_key
        }

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }