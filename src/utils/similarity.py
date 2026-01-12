"""Модуль сравнивания"""

from pysentence_similarity import Model, Storage
from pysentence_similarity.utils import compute_score


class Similarity:
    def __init__(
        self,
        storage_name: str,
        model_name: str = "all-MiniLM-L6-v2",
        dtype: str = "fp16",
    ):
        self.storage_name = storage_name
        self.model = Model(model_name, dtype=dtype)
        self.storage = self._ensure_storage()
        self.storage_path = f"storage/{self.storage_name}.h5"

    def add_to_storage(self, text: str):
        """
        Добавляет текст в хранилище.

        :param text: текст для добавления в хранилище
        """
        embeddings = self.model.encode(text)
        self.storage.add(text, embeddings)
        self.storage.save(self.storage_name)

    def get_scope(self, text: str) -> list[float]:
        """
        Вычисляет близость текста к содержимому хранилища.

        :param text: текст для вычисления близости
        :return: список пар с текстом и его близостью
        """
        source_embedding = self.model.encode(text)
        return compute_score(self.storage, source_embedding)

    def _ensure_storage(self) -> Storage:
        try:
            return Storage.load(self.storage_path)
        except (OSError, FileNotFoundError):
            storage = Storage()
            storage.save(self.storage_path)
            return Storage.load(self.storage_path)


python_similarity = Similarity("python")
