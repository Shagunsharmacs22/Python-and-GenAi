from datetime import datetime, timedelta


class ApiKeyManager:
    def __init__(self):
        self.key_store = {}

    def store_key(self, service_name, key, expires_at):
        self.key_store[service_name] = {"key": key, "expires": expires_at}

    def rotate_key_if_expired(self, service_name):
        key_data = self.key_store[service_name]
        if datetime.now() >= key_data["expires"]:
            new_key = "xyz789"
            self.key_store[service_name] = {
                "key": new_key,
                "expires": datetime.now() + timedelta(days=30),
            }
            return f"New Key Generated: {new_key}"
        return f"Current Key Active: {key_data['key']}"


def main():
    manager = ApiKeyManager()
    manager.store_key("hr_service", "abc123", datetime.now() - timedelta(days=1))
    print(manager.rotate_key_if_expired("hr_service"))


if __name__ == "__main__":
    main()
