# locust/locustfile.py

import random
from locust import HttpUser, task, between

from constants import course_ids

API_BASE = "https://api.edgecoursebd.com/api"  # Replace with your API's base URL


class WebsiteUser(HttpUser):
    wait_time = between(1, 5)

    # def on_start(self):
    #     """Optional: Login if your API requires authentication"""
    #     response = self.client.post(
    #         f"{API_BASE}/api/login/",
    #         json={"username": "testuser", "password": "testpass"}
    #     )
    #     if response.status_code == 200:
    #         token = response.json().get("access")
    #         self.client.headers.update({"Authorization": f"Bearer {token}"})

    @task
    def get_landing_data(self):
        """Example GET request"""
        self.client.get(f"{API_BASE}/home/landing-data/", name="Landing Data")

    # @task
    # def get_course_details(self):
    #     random_course_id = random.choice(course_ids)
    #     # print(f"🚀 Fetching course details for course ID: {random_course_id}")
    #     self.client.get(
    #         f"{API_BASE}/course-detail/{random_course_id}/", name="Course Detail"
    #     )
