"""Central application settings loaded from environment variables."""

from functools import lru_cache
from typing import Any, Dict, Optional

from pydantic import BaseSettings, Field, PostgresDsn, validator


class KafkaSettings(BaseSettings):
    brokers: str = Field("localhost:19092", env="KAFKA_BROKERS")
    schema_registry_url: Optional[str] = Field(None, env="KAFKA_SCHEMA_REGISTRY_URL")
    security_protocol: str = Field("PLAINTEXT", env="KAFKA_SECURITY_PROTOCOL")


class RedisSettings(BaseSettings):
    url: str = Field("redis://localhost:6379", env="REDIS_URL")
    cache_ttl_seconds: int = Field(300, env="REDIS_CACHE_TTL_SECONDS")


class DatabaseSettings(BaseSettings):
    url: PostgresDsn = Field(
        "postgresql+asyncpg://spec:spec@localhost:5432/spec",
        env="DATABASE_URL",
    )
    pool_size: int = Field(10, env="DATABASE_POOL_SIZE")
    max_overflow: int = Field(20, env="DATABASE_MAX_OVERFLOW")


class BrokerSettings(BaseSettings):
    mode: str = Field("paper", env="BROKER_MODE")
    api_key: Optional[str] = Field(None, env="BROKER_API_KEY")
    api_secret: Optional[str] = Field(None, env="BROKER_API_SECRET")
    base_url: Optional[str] = Field(None, env="BROKER_BASE_URL")


class ObservabilitySettings(BaseSettings):
    otlp_endpoint: str = Field("http://localhost:4317", env="OTLP_ENDPOINT")
    service_name: str = Field("hank-backend", env="SERVICE_NAME")
    prometheus_port: int = Field(9000, env="PROMETHEUS_PORT")


class Settings(BaseSettings):
    environment: str = Field("local", env="ENVIRONMENT")
    kafka: KafkaSettings = KafkaSettings()
    redis: RedisSettings = RedisSettings()
    database: DatabaseSettings = DatabaseSettings()
    broker: BrokerSettings = BrokerSettings()
    observability: ObservabilitySettings = ObservabilitySettings()
    feature_flags: Dict[str, bool] = Field(default_factory=dict, env="FEATURE_FLAGS")

    @validator("feature_flags", pre=True)
    def _parse_feature_flags(cls, value: Any) -> Dict[str, bool]:  # noqa: D417
        if not value:
            return {}
        if isinstance(value, dict):
            return {str(k): bool(v) for k, v in value.items()}
        pairs = str(value).split(",")
        result: Dict[str, bool] = {}
        for pair in pairs:
            if not pair:
                continue
            key, _, flag = pair.partition(":")
            result[key.strip()] = flag.strip().lower() in {"1", "true", "yes", "on"}
        return result


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached instance of the global Settings object."""

    return Settings()
