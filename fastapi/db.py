import asyncpg

PROTOCOL = "postgresql"
USERNAME = "server_b2"
PASSWORD = "P@ssw0rd"
HOST = "localhost"
PORT = 5432
DATABASE = "database"

POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

# async def connection():
#     conn = await asyncpg.connect(POSTGRESQL_URL)
#     print(conn)

# execute sql
async def execute(sql):
    conn = await asyncpg.connect(POSTGRESQL_URL)
    result = await conn.fetch(sql)
    await conn.close()
    return conn.close()


# Create Table
async def create_table(name):
    sql = f"""
    CREATE TABLE IF NOT EXISTS {name} (
        id SERIAL PRIMARY KEY
    )
    """
async def create_user():
    
    ...
async def read_user():

    ...


if __name__ == "__main__":
    import asyncio
    asyncio.run(create_table(Ratha))
    print("seccess")