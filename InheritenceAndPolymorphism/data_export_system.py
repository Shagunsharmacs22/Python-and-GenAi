import json


class Exporter:
    def export(self, data):
        raise NotImplementedError("Subclasses must implement export().")


class CSVExporter(Exporter):
    def export(self, data):
        print("Exporting data as CSV...")
        print(",".join(f"{key}={value}" for key, value in data.items()))


class JSONExporter(Exporter):
    def export(self, data):
        print("Exporting data as JSON...")
        print(json.dumps(data))


class XMLExporter(Exporter):
    def export(self, data):
        print("Exporting data as XML...")
        xml_data = "".join(f"<{key}>{value}</{key}>" for key, value in data.items())
        print(f"<root>{xml_data}</root>")


def main():
    exporters = [CSVExporter(), JSONExporter(), XMLExporter()]
    for exporter in exporters:
        exporter.export({"name": "Alex"})


if __name__ == "__main__":
    main()
