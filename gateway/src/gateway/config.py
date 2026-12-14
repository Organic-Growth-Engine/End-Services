import os

from dotenv import load_dotenv

load_dotenv()

facebook_env = {
    # Facebook Page access token. The token must have the pages_manage_posts,
    # pages_read_engagement and pages_show_list permissions.
    "FB_PAGE_ACCESS_TOKEN": os.getenv("FB_PAGE_ACCESS_TOKEN", "TEST"),
    # Facebook Page id that content is published to.
    "FB_PAGE_ID": os.getenv("FB_PAGE_ID", "123456"),
    # Graph API version to pin requests to.
    "FB_API_VERSION": os.getenv("FB_API_VERSION", "v27.0"),
    # Graph API host.
    "FB_API_BASE_URL": os.getenv("FB_API_BASE_URL", "https://graph.facebook.com"),
}

instagram_env = {
    # Business Integration System User access token (Instagram API with Unified Login).
    # Requires the instagram_basic and instagram_content_publish permissions.
    "IG_ACCESS_TOKEN": os.getenv("IG_ACCESS_TOKEN", ""),
    # Instagram professional account ID.
    "IG_USER_ID": os.getenv("IG_USER_ID", ""),
    # Graph API version to pin requests to.
    "IG_API_VERSION": os.getenv("IG_API_VERSION", "v27.0"),
    # API host. Unified Login uses the Facebook Graph API.
    "IG_API_BASE_URL": os.getenv("IG_API_BASE_URL", "https://graph.facebook.com"),
}

x_env = {
    # OAuth 1.0a credentials from your app in the X Developer Console (console.x.com).
    # The app needs "Read and write" permissions. Generate the access token and secret
    # after setting that permission, or they stay read-only.
    "X_API_KEY": os.getenv("X_API_KEY", ""),
    "X_API_SECRET": os.getenv("X_API_SECRET", ""),
    "X_ACCESS_TOKEN": os.getenv("X_ACCESS_TOKEN", ""),
    "X_ACCESS_TOKEN_SECRET": os.getenv("X_ACCESS_TOKEN_SECRET", ""),
    # Optional.
    "X_API_BASE_URL": os.getenv("X_API_BASE_URL", "https://api.x.com"),
    "X_REQUEST_TIMEOUT": os.getenv("X_REQUEST_TIMEOUT", "60"),
    # 280 weighted characters for regular accounts. Raise only for X Premium accounts.
    "X_MAX_POST_LENGTH": os.getenv("X_MAX_POST_LENGTH", "280"),
    # Largest video (bytes) the service will download before uploading. Default 512 MB.
    "X_MAX_VIDEO_BYTES": os.getenv("X_MAX_VIDEO_BYTES", "536870912"),
}

telegram_env = {}

for k, v in os.environ.copy().items():
    facebook_env[k] = v
    instagram_env[k] = v
    x_env[k] = v
    telegram_env[k] = v
