from pydantic_settings import BaseSettings, SettingsConfigDict


class Telegram(BaseSettings):
    token: str = 'token'

    model_config = SettingsConfigDict(env_prefix='telegram_', env_file='.env')


class Google(BaseSettings):
    bucket: str = 'bucket'

    model_config = SettingsConfigDict(env_prefix='google_', env_file='.env')


class Algolia(BaseSettings):
    app: str = 'app'
    token: str = 'token'
    index: str = 'index'

    model_config = SettingsConfigDict(env_prefix='algolia_', env_file='.env')
