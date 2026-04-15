import logging
from pathlib import Path
import gspread_asyncio

from google.oauth2.service_account import Credentials
from gspread_asyncio import (
    AsyncioGspreadWorksheet,
    AsyncioGspreadSpreadsheet,
    AsyncioGspreadClient,
)

from src.config import settings

logger = logging.getLogger(__name__)


class GoogleSheetsClient:
    CREDENTIALS_FILENAME = settings.base_dir / "credentials.json"

    def __init__(self):
        self.ws: AsyncioGspreadWorksheet | None = None
        self.sheet: AsyncioGspreadSpreadsheet | None = None
        self.client: AsyncioGspreadClient | None = None

        self.agcm = gspread_asyncio.AsyncioGspreadClientManager(self._get_creds)

    def _get_creds(self) -> None:
        creds = Credentials.from_service_account_file(str(self.CREDENTIALS_FILENAME))
        return creds.with_scopes(["https://www.googleapis.com/auth/spreadsheets"])

    async def setup(self) -> None:
        self.client = await self.agcm.authorize()
        self.sheet = await self.client.open_by_key(settings.spreadsheet_id)
        self.ws = await self.sheet.get_worksheet(0)

        logger.info("Successfully connected to Google Sheets")

    async def write_row(self, row: list[str]) -> None:
        await self.ws.append_row(row)

    async def get_rows(self) -> list[list[str]]:
        return (await self.ws.get_all_values())[1:]
