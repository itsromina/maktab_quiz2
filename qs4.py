from random import randint
from abc import ABC, abstractmethod


class FileSystemObject(ABC):
    @abstractmethod
    def get_size(self):
        ...


class File(FileSystemObject):
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size

    def get_size(self):
        return self.size

    def __str__(self):
        return f"File(name={self.name}, size={self.size}KB)"


class Folder(FileSystemObject):
    def __init__(self, name: str, contents: list):
        self.name = name
        self.contents = contents

    def get_size(self):
        return sum(item.get_size() for item in self.contents)

    @classmethod
    def from_names(cls, folder_name: str, name_list: list):
        files = [File(name, randint(1, 100)) for name in name_list]
        return cls(folder_name, files)

    @staticmethod
    def is_large_file(file_obj):
        return isinstance(file_obj, File) and file_obj.size > 50

    def list_large_files(self):
        large_files = list(filter(lambda f: self.is_large_file(f), self.contents))
        return large_files

    def __str__(self):
        return f"Folder(name={self.name}, total_size={self.get_size()}KB, contents={[str(c) for c in self.contents]})"


folder = Folder.from_names("MyFolder", ["file1.txt", "file2.txt", "file3.txt", "file4.txt"])
print(folder)
for f in folder.list_large_files():
    print(f)