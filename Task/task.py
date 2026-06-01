from datetime import datetime
class Task:
    def __init__(self, title: str, description: str, priority: int, due_date: datetime):
        self.__title: str = title
        self.__description: str = description
        self.__priority: int = priority
        self.__creation_date: datetime = datetime.now()
        self.__due_date: datetime = due_date
        self.__completion_date: datetime | None = None
        self.__completed: bool = False
        self.__subtasks: list[Task] = []
        self.__parent_task: Task | None = None
        self.__progress: float = 0


    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str):
        self.__title = value

    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str):
        self.__description = value

    @property
    def priority(self) -> int:
        return self.__priority

    @priority.setter
    def priority(self, value: int):
        self.__priority = value

    @property
    def creation_date(self) -> datetime:
        return self.__creation_date

    @property
    def due_date(self) -> datetime:
        return self.__due_date

    @due_date.setter
    def due_date(self, value: datetime):
        self.__due_date = value

    @property
    def completion_date(self) -> datetime | None:
        return self.__completion_date

    @completion_date.setter
    def completion_date(self, value: datetime | None):
        self.__completion_date = value

    @property
    def completed(self) -> bool:
        return self.__completed

    @completed.setter
    def completed(self, value: bool):
        self.__completed = value

    @property
    def subtasks(self) -> list['Task']:
        return self.__subtasks

    @subtasks.setter
    def subtasks(self, value: list['Task']):
        self.__subtasks = value

    def add_subtask(self, subtask: 'Task'):
        self.__subtasks.append(subtask)
        subtask.parent_task = self

    def remove_subtask(self, subtask: 'Task'):
        if subtask in self.__subtasks:
            self.__subtasks.remove(subtask)
            subtask.parent_task = None

    @property
    def parent_task(self) -> 'Task | None':
        return self.__parent_task

    @parent_task.setter
    def parent_task(self, value: 'Task | None'):
        self.__parent_task = value

    @property
    def progress(self) -> float:
        return self.__progress

    @progress.setter
    def progress(self, value: float):
        self.__progress = value