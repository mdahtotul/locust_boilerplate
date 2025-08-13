# locust/locustfile.py

import random
from locust import HttpUser, task, between

from constants import course_ids

# API_BASE = "http://localhost:8001/api"  # Replace with your API's base URL
API_BASE = "https://api.edgecoursebd.com/api"  # Replace with your API's base URL


class WebsiteUser(HttpUser):
    wait_time = between(1, 5)

    @task
    def get_landing_data(self):
        """Example GET request"""
        response = self.client.get(
            f"{API_BASE}/home/landing-data/", name="Landing Data"
        )

        # print(f"🚀 Response: {response.__dict__}")

    # @task
    # def get_course_details(self):
    #     random_course_id = random.choice(course_ids)
    #     # print(f"🚀 Fetching course details for course ID: {random_course_id}")
    #     self.client.get(
    #         f"{API_BASE}/course-detail/{random_course_id}/", name="Course Detail"
    #     )
