from typing import Optional, Any
import logging

client: Optional[Any] = None

try:
    from clickhouse_connect import get_client
    from app.core.config import settings
    from app.core.logger import logger
except Exception as e:
    logger = logging.getLogger(__name__)
    logger.error(f"Failed to import dependencies for ClickHouse: {e}")
    client = None
else:
    try:
        client = get_client(
            host=settings.clickhouse_host,
            port=settings.clickhouse_port,
            database=settings.clickhouse_database,
            username=settings.clickhouse_user,
            password=settings.clickhouse_password,
            secure=settings.clickhouse_port == 8443,
        )
        logger.info("✅ Connected to ClickHouse")
    except Exception as e:
        logger.error(f"❌ ClickHouse connection failed: {e}")
        client = None