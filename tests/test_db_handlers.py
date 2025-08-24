import unittest
from backend.db.postgres_handler import PostgresHandler
from backend.db.mongo_handler import MongoHandler

class TestDBHandlers(unittest.TestCase):
    def setUp(self):
        self.pg_handler = PostgresHandler(dsn="postgresql://user:pass@localhost:5432/features")
        self.mongo_handler = MongoHandler(uri="mongodb://localhost:27017", db_name="feature_store")

    def test_postgres_connection(self):
        self.assertTrue(self.pg_handler.connect())

    def test_mongo_connection(self):
        self.assertTrue(self.mongo_handler.connect())

    def test_postgres_read_write(self):
        feature = {"user_id": 123, "feature": "activity_score", "value": 0.8}
        self.pg_handler.write_feature(feature)
        result = self.pg_handler.read_feature("activity_score", user_id=123)
        self.assertEqual(result["value"], 0.8)

    def test_mongo_read_write(self):
        feature = {"user_id": 456, "feature": "click_rate", "value": 0.42}
        self.mongo_handler.write_feature(feature)
        result = self.mongo_handler.read_feature("click_rate", user_id=456)
        self.assertEqual(result["value"], 0.42)

if __name__ == '__main__':
    unittest.main()
