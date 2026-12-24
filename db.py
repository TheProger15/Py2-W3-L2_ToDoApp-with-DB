import asyncpg

from config import DATABASE_URL


def get_connection():
    return asyncpg.create_pool(
        DATABASE_URL,
        min_size=2,
        max_size=10
    )

async def create_tables(pool):
    await pool.execute('''
    create table if not exists tasks (
        id serial primary key,
        title varchar(100) not null,
        description text,
        priority int not null default 2 check(priority in (1, 2, 3)),
        is_done boolean default false,
        created_at timestamp default now()
        );
    ''')