class Report:
    def generate(self):
        print("Generating generic report...")


class PDFReport(Report):
    def generate(self):
        print("Generating PDF report...")


class ExcelReport(Report):
    def generate(self):
        print("Generating Excel report...")


def main():
    reports = [PDFReport(), ExcelReport()]
    for report in reports:
        report.generate()


if __name__ == "__main__":
    main()
