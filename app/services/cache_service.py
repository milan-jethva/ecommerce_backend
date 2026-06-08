import json
from app.db.redis import get_redis
from app.utils.logger import get_logger

logger = get_logger(__name__)

redis = get_redis()

PRODUCTS_CACHE_KEY = "products:all"
CATEGORIES_CACHE_KEY = "categories:all"
CACHE_TTL = 300  # 5 minutes


def get_cached(key: str):
    try:
        data = redis.get(key)
        if data:
            logger.info(f"Cache hit: {key}")
            return json.loads(data)
        logger.info(f"Cache miss: {key}")
        return None
    except Exception as e:
        logger.error(f"Redis get error: {e}")
        return None


def set_cache(key: str, data, ttl: int = CACHE_TTL):
    try:
        redis.set(key, json.dumps(data), ex=ttl)
        logger.info(f"Cache set: {key}")
    except Exception as e:
        logger.error(f"Redis set error: {e}")


def delete_cache(key: str):
    try:
        redis.delete(key)
        logger.info(f"Cache deleted: {key}")
    except Exception as e:
        logger.error(f"Redis delete error: {e}")


def clear_products_cache():
    delete_cache(PRODUCTS_CACHE_KEY)


def clear_categories_cache():
    delete_cache(CATEGORIES_CACHE_KEY)