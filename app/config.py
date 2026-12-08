import os


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY", "2964bcebb960b8d95a91bc78b832c38359090856334f933cbe3e30c02edc48f8"
    )
    SQLALCHEMY_TRACK_MODIFICATION = False


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///notes.db"


config_by_name = {"development": DevelopmentConfig}
