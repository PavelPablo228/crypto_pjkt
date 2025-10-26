import clickhouse_connect
from clickhouse_connect import get_client
from app.core.config import settings
from app.core.logger import logger
from typing import Optional

client: Optional[object] = None

def get_clickhouse_client():
    try:
        client = clickhouse_connect.get_client(
            host=settings.clickhouse_host,
            port=settings.clickhouse_port,
            database=settings.clickhouse_database,
            username=getattr(settings, "clickhouse_user", "default"),
            password=getattr(settings, "clickhouse_password", ""),
            secure=settings.clickhouse_port == 8443,
        )
        logger.info("Connected to remote ClickHouse")
        return client
    except Exception as e:
        logger.error(f"ClickHouse connection failed: {e}")
        raise

try:
    client = get_clickhouse_client()
except Exception as e:
    client = None
    logger.error("ClickHouse client not initialized — check connection settings.")