from typing import Dict, List, Optional
from schemas.tasks_schemas import Task, TaskCreate


class TaskService:
    def __init__(self):
        """
        Реализовал через словарь,
        чтобы был доступ за O(1) при поиске элемента по id.
        """
        self.tasks: Dict[int, Task] = {}
        self.current_id = 1

    def create(self, data: TaskCreate) -> Task:
        """
        Добавление нового элемента.

            Args:
                data(TaskCreate): новый объект (задача).
            Returns:
                task(Task): объект задачи.
        """
        task = Task(id=self.current_id, **data.dict())
        self.tasks[self.current_id] = task
        self.current_id += 1
        return task

    def get_all(self) -> List[Task]:
        """
        Получить все объекты.

            Returns:
                tasks(List[Task]): список объектов задач.

        """
        return list(self.tasks.values())

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Возвращает задачу по task_id.

            Args:
                task_id(int): id задачи.
            Returns:

        """
        return self.tasks.get(task_id)

    def delete(self, task_id: int) -> bool:
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True