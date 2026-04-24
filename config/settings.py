"""
إعدادات التطبيق — Rafid
=========================

تُحمَّل من ملف `.env` في جذر المشروع باستخدام pydantic-settings.
نقطة التبديل الوحيدة لاستبدال OpenAI بـ ALLaM في الإنتاج:
غيّر قيمة ``OPENAI_MODEL_PRIMARY`` أو أعد تعريف ``get_llm()``
في طبقة العملاء.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# جذر المشروع — لا تعتمد على cwd
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent
ENV_FILE: Path = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    """إعدادات التطبيق المُحمّلة من البيئة."""

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ---------- App ----------
    app_name: str = Field(default="Rafid", alias="APP_NAME")
    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    # ---------- OpenAI ----------
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_model_primary: str = Field(
        default="gpt-4o",
        alias="OPENAI_MODEL_PRIMARY",
        description="النموذج الأساسي للتقييم والمعايير والتغذية الراجعة.",
    )
    openai_model_critic: str = Field(
        default="gpt-4o-mini",
        alias="OPENAI_MODEL_CRITIC",
        description="نموذج مختلف للوكيل الناقد — تنوّع نموذجي مقصود.",
    )

    # ---------- Qdrant ----------
    qdrant_url: str = Field(
        default="http://localhost:6333", alias="QDRANT_URL"
    )
    qdrant_collection: str = Field(
        default="rafid_curriculum", alias="QDRANT_COLLECTION"
    )

    # ---------- Embeddings ----------
    embedding_model: str = Field(
        default="BAAI/bge-m3", alias="EMBEDDING_MODEL"
    )

    # ---------- Critic thresholds ----------
    critic_disagreement_threshold: float = Field(
        default=2.0,
        alias="CRITIC_DISAGREEMENT_THRESHOLD",
        description=(
            "عتبة الاختلاف (بالنقاط) بين التقييم الأساسي والناقد. "
            "عند التجاوز → تُحوَّل الحالة إلى Human-in-the-Loop."
        ),
    )

    # ---------- Paths ----------
    @property
    def data_dir(self) -> Path:
        return PROJECT_ROOT / "data"

    @property
    def curriculum_dir(self) -> Path:
        return self.data_dir / "curriculum"

    @property
    def rubrics_dir(self) -> Path:
        return self.data_dir / "rubrics"

    @property
    def sample_essays_dir(self) -> Path:
        return self.data_dir / "sample_essays"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Singleton للإعدادات — استخدمه في كل مكان."""
    return Settings()


# تصدير مباشر للراحة
settings = get_settings()
