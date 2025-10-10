"""Bootstrap Kafka topics and schema registry entries for local development."""

import asyncio
from dataclasses import dataclass
from typing import Iterable

from aiokafka import AIOKafkaAdminClient, NewTopic
from aiokafka.errors import TopicAlreadyExistsError


@dataclass(frozen=True)
class TopicConfig:
    name: str
    partitions: int = 3
    replication_factor: int = 1


TOPICS: Iterable[TopicConfig] = (
    TopicConfig(name="ticks", partitions=6),
    TopicConfig(name="order_book", partitions=6),
    TopicConfig(name="trade_signals", partitions=3),
)


async def create_topics(bootstrap_servers: str) -> None:
    admin = AIOKafkaAdminClient(bootstrap_servers=bootstrap_servers)
    await admin.start()
    try:
        new_topics = [
            NewTopic(
                name=topic.name,
                num_partitions=topic.partitions,
                replication_factor=topic.replication_factor,
            )
            for topic in TOPICS
        ]
        await admin.create_topics(new_topics=new_topics, validate_only=False)
        print(f"Created topics: {[topic.name for topic in TOPICS]}")
    except TopicAlreadyExistsError:
        print("Topics already exist; skipping creation.")
    except Exception as exc:  # noqa: BLE001
        print(f"Topic creation encountered an issue: {exc}")
    finally:
        await admin.close()


def main() -> None:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(create_topics(bootstrap_servers="localhost:19092"))


if __name__ == "__main__":
    main()
