"""DigitalOcean Spaces storage client using boto3."""

import os
from typing import Optional

import boto3
from dotenv import load_dotenv

load_dotenv(override=True)


class DigitalOceanSpacesClient:
    """Client for interacting with DigitalOcean Spaces."""

    def __init__(self, region=None, bucket=None, api_key=None, secret_key=None):
        self.region = region or os.getenv("SPACES_REGION")
        self.bucket = bucket or os.getenv("SPACES_BUCKET")
        api_key = api_key or os.getenv("SPACES_API_KEY")
        secret_key = secret_key or os.getenv("SPACES_SECRET_KEY")
        if not all([self.region, self.bucket, api_key, secret_key]):
            raise ValueError(
                "Missing required parameters. Provide region, bucket, api_key, and secret_key "
                "either as arguments or via environment variables: "
                "SPACES_REGION, SPACES_BUCKET, SPACES_API_KEY, SPACES_SECRET_KEY"
            )
        self.endpoint = f"https://{self.region}.digitaloceanspaces.com"
        self.client = boto3.client(
            "s3",
            region_name=self.region,
            endpoint_url=self.endpoint,
            aws_access_key_id=api_key,
            aws_secret_access_key=secret_key,
        )

    def upload_fileobj(self, file_obj, object_name, content_type=None, acl="public-read"):
        extra_args = {"ACL": acl}
        if content_type:
            extra_args["ContentType"] = content_type
        self.client.upload_fileobj(file_obj, self.bucket, object_name, ExtraArgs=extra_args)
        return f"{self.endpoint}/{self.bucket}/{object_name}"

    def fetch_object(self, object_name):
        return self.client.get_object(Bucket=self.bucket, Key=object_name)

    def get_public_url(self, object_name):
        return f"{self.endpoint}/{self.bucket}/{object_name}"
