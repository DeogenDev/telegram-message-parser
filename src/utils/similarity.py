"""Модуль сравнивания"""

from pysentence_similarity import Model, Storage
from pysentence_similarity.utils import compute_score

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
            # Читаем существующие datasets в словарь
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
        self.storage.save(self.storage_name)

    def get_scope(self, text: str) -> list[float]:
        """
        Вычисляет близость текста к содержимому хранилища.

        :param text: текст для вычисления близости
        :return: список пар с текстом и его близостью
        """
        source_embedding = self.model.encode(text)
        return compute_score(self.storage, source_embedding)

    def _ensure_storage(self) -> H5Storage:
        try:
            return H5Storage.load(filename=self.storage_path)
        except (OSError, FileNotFoundError):
            storage = H5Storage()
            storage.save(filename=self.storage_path)
            return storage
