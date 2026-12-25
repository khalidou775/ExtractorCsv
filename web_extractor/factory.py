from .base import BaseExtractor
from .config import SourceConfig
from .CsvDownloader_Extractor import CsvDownloader
from .storage import LocalStorage

class ExtractorFactory:
    """Registre extensible de classes d'extraction."""
    registry: dict[str, type[BaseExtractor]] = {"csv": CsvDownloader}

    @classmethod
    def create(cls, config: SourceConfig, storage: LocalStorage | None = None) -> BaseExtractor:
        return cls.registry[config.type](config, storage)

    @classmethod
    def register(cls, name: str, extractor: type[BaseExtractor]) -> None:
        cls.registry[name] = extractor
