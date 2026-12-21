"""Adds a new build to config.json. It always starts as a test build: sendToEveryone is false."""
import json, sys

def add(config, build):
    old = config.get("latest") or {}
    if old.get("sendToEveryone") and old.get("versionCode"):
        # People who already get the previous build must keep getting it while the new one is tested.
        config["everyone"] = {k: v for k, v in old.items() if k != "sendToEveryone"}
    config["latest"] = {"sendToEveryone": False, **build}
    return config

if __name__ == "__main__":
    path, build = sys.argv[1], json.load(open(sys.argv[2]))
    config = add(json.load(open(path, encoding="utf-8")), build)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
        f.write("\n")
