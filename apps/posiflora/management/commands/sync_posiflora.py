import logging

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from apps.posiflora.client import PosifloraError
from apps.posiflora.models import PosifloraSyncState
from apps.posiflora.sync import PosifloraSyncer

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Синхронизирует данные из Posiflora в БД проекта."

    def add_arguments(self, parser):
        parser.add_argument(
            "--entities",
            default="",
            help="Список сущностей через запятую: stores,categories,bouquets,inventory_items,orders,customers",
        )
        parser.add_argument(
            "--full",
            action="store_true",
            help="Полная синхронизация (игнорировать курсор и подтянуть всё заново)",
        )

    def handle(self, *args, **options):
        entities = [e.strip() for e in (options.get("entities") or "").split(",") if e.strip()]
        if not entities:
            entities = settings.POSIFLORA_SYNC_ENTITIES

        valid = set(PosifloraSyncState.Entity.values)
        unknown = [e for e in entities if e not in valid]
        if unknown:
            raise CommandError(
                f"Неизвестные сущности: {', '.join(unknown)}. Допустимо: {', '.join(sorted(valid))}"
            )

        if not settings.POSIFLORA_DOMAIN or not settings.POSIFLORA_API_KEY:
            raise CommandError(
                "Не заданы POSIFLORA_DOMAIN и/или POSIFLORA_API_KEY. "
                "Добавьте их в .env перед запуском синхронизации."
            )

        full = options.get("full", False)
        self.stdout.write(
            f"Запуск синхронизации Posiflora (full={full}, entities={', '.join(entities)})"
        )

        try:
            syncer = PosifloraSyncer(full=full)
            results = syncer.run(entities)
        except PosifloraError as exc:
            raise CommandError(f"Ошибка клиента Posiflora: {exc}") from exc

        failures = 0
        for result in results:
            if result.ok:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"[{result.entity}] создано={result.created} обновлено={result.updated} "
                        f"пропущено={result.skipped}"
                    )
                )
            else:
                failures += 1
                self.stdout.write(self.style.ERROR(f"[{result.entity}] ошибка: {result.error}"))

        if failures:
            raise CommandError(f"Синхронизация завершилась с ошибками: {failures} сущностей")
        self.stdout.write(self.style.SUCCESS("Синхронизация завершена успешно."))
