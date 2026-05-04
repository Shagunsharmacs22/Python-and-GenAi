def merge_configurations(*configs):
    merged_config = {}

    for config in configs:
        merged_config.update(config)

    return merged_config


config_one = {"timeout": 10}
config_two = {"timeout": 20, "debug": True}

print(merge_configurations(config_one, config_two))
