# pamfilico-python-storage

S3-compatible object storage client for DigitalOcean Spaces.

## Installation

```bash
pip install git+https://github.com/pamfilico/pamfilico-python-storage.git
```

## Usage

```python
from pamfilico_storage import DigitalOceanSpacesClient

client = DigitalOceanSpacesClient(
    region="nyc3",
    bucket="my-bucket",
    api_key="your-key",
    secret_key="your-secret",
)

# Upload
with open("image.png", "rb") as f:
    url = client.upload_fileobj(f, "users/123/logo.png", content_type="image/png")

# Fetch
obj = client.fetch_object("users/123/logo.png")

# Get URL
url = client.get_public_url("users/123/logo.png")
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `SPACES_REGION` | DigitalOcean Spaces region (e.g. nyc3) |
| `SPACES_BUCKET` | Bucket name |
| `SPACES_API_KEY` | API key |
| `SPACES_SECRET_KEY` | Secret key |
