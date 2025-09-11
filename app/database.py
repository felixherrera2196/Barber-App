"""MongoDB database configuration for the Barber app."""

from pymongo import MongoClient
import os


# Allow the MongoDB URL to be configured via environment variable while
# providing a sensible default for local development.
MONGODB_URL = os.environ.get("MONGODB_URL", "mongodb://localhost:27017")


# Create a single client instance that can be reused across the
# application. The client will lazily connect to the server, so simply
# instantiating it here will not perform any network operations.
client = MongoClient(MONGODB_URL)


# Expose the application's database object. Tests can monkeypatch this
# attribute to use an in-memory MongoDB such as ``mongomock``.
db = client["barber"]

