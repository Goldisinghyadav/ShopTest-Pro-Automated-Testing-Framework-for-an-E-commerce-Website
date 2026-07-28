import os
import configparser

class ConfigReader:
    _config = None

    @classmethod
    def initialize(cls):
        if cls._config is None:
            cls._config = configparser.ConfigParser()
            # Locate config.ini relative to this file
            current_dir = os.path.dirname(os.path.abspath(__file__))
            config_path = os.path.join(current_dir, "..", "config", "config.ini")
            
            if not os.path.exists(config_path):
                raise FileNotFoundError(f"Configuration file not found at: {config_path}")
            
            cls._config.read(config_path)

    @classmethod
    def get_value(cls, section, key):
        cls.initialize()
        return cls._config.get(section, key)

    @classmethod
    def get_int(cls, section, key):
        cls.initialize()
        return cls._config.getint(section, key)

    @classmethod
    def get_boolean(cls, section, key):
        cls.initialize()
        return cls._config.getboolean(section, key)

    @classmethod
    def get_url(cls):
        return cls.get_value("common", "url")

    @classmethod
    def get_username(cls):
        return cls.get_value("common", "username")

    @classmethod
    def get_password(cls):
        return cls.get_value("common", "password")

    @classmethod
    def get_browser(cls):
        return cls.get_value("common", "browser")

    @classmethod
    def get_timeout(cls):
        return cls.get_int("common", "timeout")

    @classmethod
    def get_headless(cls):
        return cls.get_boolean("common", "headless")

    @classmethod
    def get_db_path(cls):
        return cls.get_value("database", "db_path")

    @classmethod
    def get_api_url(cls):
        return cls.get_value("api", "base_url")
