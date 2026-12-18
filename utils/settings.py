from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    SettingsConfigDict(env_file='.env')

    # Database default variables, uses PostgresSQL running at port 5432 as default
    database_host: str=Field(default='localhost', alias='DATABASE_HOST')
    database_port: int=Field(default=5432, alias='DATABASE_PORT')
    database_username: str=Field(default='postgres', alias='DATABASE_USERNAME')
    database_password: str=Field(default='', alias='DATABASE_PASSWORD')
    database_name: str=Field(default='yin_mcp', alias='DATABASE_NAME')




settings = Settings()