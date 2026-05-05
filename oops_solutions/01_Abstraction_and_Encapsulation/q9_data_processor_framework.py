# Problem 9: DataProcessor Framework
# Abstract class with load_data, process_data, export_data methods.

from abc import ABC, abstractmethod

class DataProcessor(ABC):
    @abstractmethod
    def load_data(self): pass

    @abstractmethod
    def process_data(self): pass

    @abstractmethod
    def export_data(self): pass

class SalesDataProcessor(DataProcessor):
    def load_data(self):    print("Loading sales data...")
    def process_data(self): print("Processing sales data...")
    def export_data(self):  print("Exporting processed data to report.csv...")

processor = SalesDataProcessor()
processor.load_data()
processor.process_data()
processor.export_data()
