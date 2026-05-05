# Problem 5: File Reader Interface
# Abstract base class with TextFileReader and CSVFileReader subclasses.

from abc import ABC, abstractmethod

class FileReader(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def parse(self):
        pass

class TextFileReader(FileReader):
    def read(self):
        print("Reading text file...")

    def parse(self):
        print("Parsing text content...")

class CSVFileReader(FileReader):
    def read(self):
        print("Reading CSV file...")

    def parse(self):
        print("Parsing CSV rows...")

readers = [TextFileReader(), CSVFileReader()]
for r in readers:
    r.read()
