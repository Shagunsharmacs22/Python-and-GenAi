def invoke(command_name, commands_dict):
    if command_name in commands_dict:
        return commands_dict[command_name]()
    return "Command not found"


commands = {
    "start": lambda: "System started",
    "stop": lambda: "System stopped",
}

print(invoke("start", commands))
