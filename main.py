import asyncio

from db import get_connection, create_tables
from tasks_repo import *
from config import PASSWORD

async def main():
    async with get_connection() as pool:
        await create_tables(pool)
        while True:
            print('''
            ===== TODO =====
            1. Show all tasks
            2. Show not done tasks
            3. Add a task
            4. Show one task
            5. Change a title
            6. Mark as done
            7. Delete a task

            0. Exit
            ''')
            choose = int(input('Choose option: '))
            match choose:
                case 0:
                    break
                case 1:    
                    data = await get_all_tasks(pool)
                    if not data:
                        print('No tasks')
                    for task in data:
                        status = f'{'[ ]' if not task['is_done'] else '[x]'}'
                        priority = ''
                        if task['priority'] == 1:
                            priority = 'high'
                        elif task['priority'] == 2:
                            priority = 'medium'
                        else:
                            priority = 'low'
                        print(status, str(task['id']) + ".", task['title'], f'({priority})')
                case 2:
                    not_done = False
                    result = await get_tasks_by_status(pool, not_done)
                    if not result:
                        print('No tasks')
                    print("= All not done tasks =")
                    for task in result:
                        status = f'{'[ ]'}'
                        priority = ''
                        if task['priority'] == 1:
                            priority = 'high'
                        elif task['priority'] == 2:
                            priority = 'medium'
                        else:
                            priority = 'low'
                        print(status, str(task['id']) + ".", task['title'], f'({priority})')
                case 3:
                    title = input('Enter task title: ')
                    description = input('Enter task description: ')
                    priority = int(input('Enter task priority from 1 to 3: '))
                    if priority == 1 or priority == 2 or priority == 3:
                        response = await add_task(pool, title, description, priority)
                        print('task added!' if response == 'INSERT 0 1' else 'ERROR')
                    else:
                        print("Priority can not be ", priority)
                        print("True priority: 1 or 2 or 3 ")
                case 4:
                    try:
                        task_id = int(input("Enter task id: "))
                        task = await get_task(pool, task_id)
                        
                        if not task:
                            print("No tasks")
                            continue
                        status = f'{'[ ]' if not task['is_done'] else '[x]'}'
                        priority = ''
                        if task['priority'] == 1:
                            priority = 'high'
                        elif task['priority'] == 2:
                            priority = 'medium'
                        else:
                            priority = 'low'
                        print(status, str(task['id']) + ".", task['title'], f'({priority})')
                    except Exception as e:
                        print("Error while get task by id: ", e)
                case 5:
                    try:
                        task_id = int(input("Enter task id: "))
                        new_title = str(input("Enter new title: "))
                        await update_title(pool, task_id, new_title)
                    except Exception as e:
                        print("Error while change title by task id: ", e)
                case 6:
                    try:
                        task_id = int(input("Enter task id: "))
                        await mark_done(pool, task_id)
                    except Exception as e:
                        print("Error while mark is done by task id: ", e)
                case 7:
                    try:
                        task_id = int(input("Enter task id: "))
                        user_password = str(input("Enter password for delete task: "))
                        if user_password == PASSWORD:
                            await delete_task(pool, task_id)
                        else:
                            print("Wrong password!")
                    except Exception as e:
                        print("Error while delete task by id: ", e)
                case _:
                    print("Unknown command number!")

asyncio.run(main())