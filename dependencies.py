from services.tasks_service import TaskService

#Singletone для хранения значений в памаяти.
#была бы бд, вернул бы в геттере класс.
task_service = TaskService()


def get_task_service() -> TaskService:
    return task_service