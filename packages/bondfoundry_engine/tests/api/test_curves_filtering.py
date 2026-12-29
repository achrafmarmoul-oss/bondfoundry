"""Offline tests ensuring list_curves forwards all filters and pagination offset (#316)."""

from __future__ import annotations

import asyncio
import datetime
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from bondfoundry.api.routers.curves import list_curves
from bondfoundry.schemas import CurveFilter, PaginationParams


class CurvesFilteringTests(unittest.TestCase):
    def test_list_curves_forwards_source_single_date_and_offset(self) -> None:
        repo = SimpleNamespace(list_all=AsyncMock(return_value=[]))
        actor = SimpleNamespace(id="actor-1")

        asyncio.run(
            list_curves(
                repository=repo,
                actor=actor,
                pagination=PaginationParams(limit=25, offset=50),
                filters=CurveFilter(
                    currency="USD",
                    date_from=datetime.date(2026, 1, 1),
                    date_to=None,
                    source="ecb",
                ),
            )
        )

        repo.list_all.assert_awaited_once_with(
            limit=25,
            offset=50,
            currency="USD",
            date_from=datetime.date(2026, 1, 1),
            date_to=None,
            source="ecb",
        )

    def test_list_curves_forwards_date_to_only(self) -> None:
        repo = SimpleNamespace(list_all=AsyncMock(return_value=[]))
        actor = SimpleNamespace(id="actor-1")

        asyncio.run(
            list_curves(
                repository=repo,
                actor=actor,
                pagination=PaginationParams(limit=10, offset=10),
                filters=CurveFilter(
                    currency=None,
                    date_from=None,
                    date_to=datetime.date(2026, 6, 30),
                    source="ust",
                ),
            )
        )

        repo.list_all.assert_awaited_once_with(
            limit=10,
            offset=10,
            currency=None,
            date_from=None,
            date_to=datetime.date(2026, 6, 30),
            source="ust",
        )


if __name__ == "__main__":
    unittest.main()
