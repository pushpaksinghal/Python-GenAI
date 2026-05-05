# Problem 8: Data Export System
# Exporter base; CSVExporter, JSONExporter, XMLExporter override export().

class Exporter:
    def export(self, data):
        print("Exporting data...")

class CSVExporter(Exporter):
    def export(self, data):
        print("Exporting data as CSV...")

class JSONExporter(Exporter):
    def export(self, data):
        print("Exporting data as JSON...")

class XMLExporter(Exporter):
    def export(self, data):
        print("Exporting data as XML...")

for e in [CSVExporter(), JSONExporter(), XMLExporter()]:
    e.export({"name": "Alex"})
