import asyncio

from sqlalchemy import text

from app.infrastructure.database.session import engine


async def check_connection() -> None:
    try:
        async with engine.connect() as connection:
            result = await connection.scalar(text("SELECT 1"))
            print(f"Database connection successful: {result}")
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(check_connection())
