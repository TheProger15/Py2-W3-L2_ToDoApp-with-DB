
async def add_task(pool, title, description=None, priority=2):
    return await pool.execute(
        '''
        insert into tasks (title, description, priority)
        values ($1, $2, $3);
        ''', title, description, priority
    )

async def get_all_tasks(pool):
    tasks = await pool.fetch('select * from tasks order by id asc;')
    return tasks
async def get_task(pool, task_id):
    task = await pool.fetchrow("select * from tasks where id = $1 ;", task_id)
    return task
async def get_tasks_by_status(pool, is_done):
    tasks = await pool.fetch("select * from tasks where is_done = $1 ;", is_done)
    return tasks
async def count_tasks(pool):
    count_taskss = await pool.fetchval("select count(id) from tasks; ")
    return count_taskss
async def count_done(pool):
    count_dones = await pool.fetchval("select count(id) from tasks where is_done = true; ")
    return count_dones
async def update_title(pool, task_id, new_title):
    result = await pool.execute("""
        update tasks
        set title = $1
        where id = $2 ; """, new_title, task_id)
    if result == "UPDATE 0":
        print("Task not found")
    else:
        print("Task updated")
async def mark_done(pool, task_id):
    result = await pool.execute("""
        update tasks
        set is_done = true
        where id = $1 ; """, task_id)
    if result == "UPDATE 0":
        print("Task not found")
    else:
        print("Task updated, Status is True ")
async def delete_task(pool, task_id):
    result = await pool.execute("delete from tasks where id = $1 ; ", task_id)
    if result == "DELETE 0":
        print("Task not found")
    else:
        print("Task deleted")

