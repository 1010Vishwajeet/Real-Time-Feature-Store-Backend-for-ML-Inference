import psycopg2
from psycopg2.extras import RealDictCursor
from typing import Any, Dict, List

class PostgresHandler:
    def __init__(self, db_config: Dict[str, str]):
        self.db_config = db_config
        self.connection = None

    def connect(self):
        self.connection = psycopg2.connect(
            dbname=self.db_config["dbname"],
            user=self.db_config["user"],
            password=self.db_config["password"],
            host=self.db_config["host"],
            port=self.db_config["port"]
        )

    def fetch_feature(self, feature_name: str, entity_id: str) -> Dict[str, Any]:
        if self.connection is None:
            self.connect()

        cursor = self.connection.cursor(cursor_factory=RealDictCursor)
        query = (
            "SELECT * FROM features "
            "WHERE feature_name = %s AND entity_id = %s "
            "ORDER BY timestamp DESC LIMIT 1;"
        )
        cursor.execute(query, (feature_name, entity_id))
        result = cursor.fetchone()
        cursor.close()
        return result

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
