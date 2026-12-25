
import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

uri = os.getenv("NEO4J_URI")
username = os.getenv("NEO4J_USERNAME")
password = os.getenv("NEO4J_PASSWORD")
database = os.getenv("NEO4J_DATABASE", "neo4j")

with GraphDatabase.driver(
    uri, auth=(username, password)
) as driver:

    driver.verify_connectivity()

    print("Neo4j connection successful!")

    records, _, _ = driver.execute_query(
        "RETURN 1 AS connection_test",
        database_=database
    )

    print("Query result:", records[0]["connection_test"])
    print("AuraDB is ready.")
