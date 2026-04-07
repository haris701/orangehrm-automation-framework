import configparser
import os

def read_config():
    config = configparser.ConfigParser()
    config.read(os.path.join("config", "config.ini"))
    return config["DEFAULT"]
