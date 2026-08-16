from abc import ABC, abstractmethod


class Note(ABC):

    def __init__(self, title, content):
        self.__title = title
        self.__content = content

    @abstractmethod
    def show_details(self):
        print("Title:", self.title)
        print("Content:", self.content)

    def get_title(self):
        return self.__title

    def get_content(self):
        return self.__content

    def set_title(self, title):
        self.__title = title

    def set_content(self, content):
        self.__content = content


class PersonalNote(Note):
    def __init__(self, title, content):
        super().__init__(title, content)

    def show_details(self):
        print("----Personal Note----")
        print("Title:", self.get_title())
        print("Content:", self.get_content())


class WorkNote(Note):
    def __init__(self, title, content):
        super().__init__(title, content)

    def show_details(self):
        print("----Work Note----")
        print("Title:", self.get_title())
        print("Content:", self.get_content())
