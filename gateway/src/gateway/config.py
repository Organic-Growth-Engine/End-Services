import os

from dotenv import load_dotenv

load_dotenv()

facebook_env = {
    # Facebook Page access token. The token must have the pages_manage_posts,
    # pages_read_engagement and pages_show_list permissions.
    "access_token": os.getenv("FB_PAGE_ACCESS_TOKEN", ""),
    # Facebook Page id that content is published to.
    "page_id": os.getenv("FB_PAGE_ID", ""),
    # Graph API version to pin requests to.
    "api_version": os.getenv("FB_API_VERSION", "v27.0"),
    # Graph API host.
    "api_base_url": os.getenv("FB_API_BASE_URL", "https://graph.facebook.com"),
}

instagram_env = {
    # Business Integration System User access token (Instagram API with Unified Login).
    # Requires the instagram_basic and instagram_content_publish permissions.
    "access_token": os.getenv("IG_ACCESS_TOKEN", ""),
    # Instagram professional account ID.
    "user_id": os.getenv("IG_USER_ID", ""),
    # Graph API version to pin requests to.
    "api_version": os.getenv("IG_API_VERSION", "v27.0"),
    # API host. Unified Login uses the Facebook Graph API.
    "api_base_url": os.getenv("IG_API_BASE_URL", "https://graph.facebook.com"),
}

x_env = {
    # OAuth 1.0a credentials from your app in the X Developer Console (console.x.com).
    # The app needs "Read and write" permissions. Generate the access token and secret
    # after setting that permission, or they stay read-only.
    "api_key": os.getenv("X_API_KEY", ""),
    "api_secret": os.getenv("X_API_SECRET", ""),
    "access_token": os.getenv("X_ACCESS_TOKEN", ""),
    "access_token_secret": os.getenv("X_ACCESS_TOKEN_SECRET", ""),
    # Optional.
    "api_base_url": os.getenv("X_API_BASE_URL", "https://api.x.com"),
    "request_timeout": os.getenv("X_REQUEST_TIMEOUT", "60"),
    # 280 weighted characters for regular accounts. Raise only for X Premium accounts.
    "max_post_length": os.getenv("X_MAX_POST_LENGTH", "280"),
    # Largest video (bytes) the service will download before uploading. Default 512 MB.
    "max_video_bytes": os.getenv("X_MAX_VIDEO_BYTES", "536870912"),
}

telegram_env = {}

for k, v in os.environ.copy().items():
    facebook_env[k] = v
    instagram_env[k] = v
    x_env[k] = v
    telegram_env[k] = v
