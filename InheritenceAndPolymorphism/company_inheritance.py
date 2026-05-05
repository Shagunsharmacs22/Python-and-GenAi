class Company:
    name = "TechCorp"


class HR(Company):
    pass


class IT(Company):
    pass


def main():
    print(HR.name, IT.name)


if __name__ == "__main__":
    main()
