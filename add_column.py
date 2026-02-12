import aiosqlite
from config import DB_NAME


async def migrate_add_last_score():
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute("PRAGMA table_info(quiz_state)") as cursor:
            columns = await cursor.fetchall()
            column_names = [col[1] for col in columns]
            if "last_score" not in column_names:
                await db.execute(
                    "ALTER TABLE quiz_state ADD COLUMN last_score INTEGER DEFAULT 0"
                )
                await db.commit()
                print("Migration done: Added last_score column.")
            else:
                print("Column last_score already exists.")


# Run this once before starting your bot
import asyncio

asyncio.run(migrate_add_last_score())
