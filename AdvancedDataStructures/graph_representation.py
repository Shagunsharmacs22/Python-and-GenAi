def display_graph(graph):
    for person, connections in graph.items():
        print(f"{person} -> {', '.join(connections)}")


def main():
    social_network = {
        "Alex": ["Riya", "John"],
        "Riya": ["Alex"],
    }

    display_graph(social_network)


if __name__ == "__main__":
    main()
