import redis
from app.core.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

redis_client = redis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)

def get_redis():
    return redis_client