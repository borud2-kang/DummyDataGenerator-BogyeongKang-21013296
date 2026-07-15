from typing import List

from src.models.sample import Sample
from src.persistence.json_repository import JsonRepository

DEFAULT_FILE_PATH = "../DataPersistence/data/samples.json"


class SampleRepository(JsonRepository[Sample]):
    def __init__(self, file_path: str = DEFAULT_FILE_PATH):
        super().__init__(
            file_path=file_path,
            to_dict=lambda sample: sample.to_dict(),
            from_dict=Sample.from_dict,
            id_field="sample_id",
        )

    def search_by_name(self, keyword: str) -> List[Sample]:
        keyword_lower = keyword.lower()
        return self.find(lambda sample: keyword_lower in sample.name.lower())
