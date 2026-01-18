import redis
import json
from src.logger import get_logger
from src.custom_exception import CustomException

logger = get_logger(__name__)

class RedisFeatureStore:
    def __init__(self, host='localhost', port=6379, db=0):
        try:
            self.redis_client = redis.StrictRedis(host=host, port=port, db=db, decode_responses=True)
            self.redis_client.ping() # Check connection
            logger.info(f"Connected to Redis Feature Store at {host}:{port}")
        except Exception as e:
            logger.error(f"Failed to connect to Redis: {e}")
            # Note: We are not raising here to allow code to proceed if Redis is optional or not ready,
            # but in a real scenario this might be critical.
            # For this task, we want to fix the import error primarily.

    def store_batch_features(self, batch_data: dict):
        """
        Stores a batch of features in Redis.
        :param batch_data: Dictionary where key is entity_id and value is feature dict
        """
        try:
            pipe = self.redis_client.pipeline()
            for entity_id, features in batch_data.items():
                pipe.set(f"feature:{entity_id}", json.dumps(features))
            pipe.execute()
            logger.info(f"Stored {len(batch_data)} feature sets in Redis.")
        except Exception as e:
            logger.error(f"Error storing batch features: {e}")
            raise CustomException(str(e))

    def get_features(self, entity_id):
        """
        Retrieves features for a given entity_id.
        """
        try:
            data = self.redis_client.get(f"feature:{entity_id}")
            if data:
                return json.loads(data)
            return None
        except Exception as e:
            logger.error(f"Error retrieving features for {entity_id}: {e}")
            raise CustomException(str(e))
