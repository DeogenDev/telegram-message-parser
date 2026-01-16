"""Модуль сравнивания"""

from pysentence_similarity import Model, Storage
from pysentence_similarity.utils import search_similar

import h5py
import os


class H5Storage:
    def __init__(self):
        # Сюда можно добавлять данные для сохранения
        self.data = {}

    @classmethod
    def load(cls, filename: str):
        if not os.path.exists(filename):
            raise FileNotFoundError(f"{filename} не найден")

        storage = cls()
        with h5py.File(filename, "r") as f:
            for key in f.keys():
                storage.data[key] = f[key][()]
        return storage

    def save(self, filename: str):
        with h5py.File(filename, "w") as f:
            # Сохраняем все данные из self.data
            for key, value in self.data.items():
                f.create_dataset(key, data=value)


class Similarity:
    def __init__(
        self,
        storage_name: str,
        model_name: str,
        dtype: str,
    ):
        self.storage_name = storage_name
        self.model = Model(model=model_name, dtype=dtype)
        self.storage_path = f"storage/{self.storage_name}.h5"
        self.storage = self._ensure_storage()

    def add_to_storage(self, text: str):
        """
        Добавляет текст в хранилище.

        :param text: текст для добавления в хранилище
        """
        embeddings = self.model.encode(text)
        self.storage.add(text, embeddings)
        self.storage.save(self.storage_path)
        print("Text added to storage")

    def get_scope(self, text: str) -> list[float]:
        """Вычисляет близость текста к содержимому хранилища."""
        query_embedding = self.model.encode(text)
        similar = search_similar(
            storage=self.storage,
            query_embedding=query_embedding,
            sort_order="asc",
            top_k=100,
        )
        scores = [item[1] for item in similar]
        return sorted(scores, reverse=True)

    def _ensure_storage(self) -> Storage:
        try:
            return Storage.load(filename=self.storage_path)
        except (OSError, FileNotFoundError):
            return self._create_storage()

    def _create_storage(self):
        sentences = [
            "Required text",
        ]
        embeddings = self.model.encode(sentences)
        storage = Storage()
        storage.add(sentences, embeddings)
        storage.save(filename=self.storage_path)
        return storage
