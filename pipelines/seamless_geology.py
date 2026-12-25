"""20万分の1日本シームレス地質図V2 の全国一括シェープファイルを取得する。"""

import hashlib
import re
import zipfile
from datetime import UTC, datetime
from pathlib import Path

import duckdb

from shared.fetch import download

URL = "https://cdn.gsj.jp/seamless/download/seamlessV2.zip"
PAGE_URL = "https://gbank.gsj.jp/seamless/use.html"
USER_AGENT = "queria-dataset-gsj"
DATA = Path("data/seamless_geology")


def map_updated_on(readme: str) -> str:
    year, month, day = re.search(r"地質図更新日\s*(\d+)年(\d+)月(\d+)日", readme).groups()
    return f"{year}-{int(month):02}-{int(day):02}"


def fetch_seamless_geology() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    archive = DATA / "seamlessV2.zip"
    download(URL, archive, user_agent=USER_AGENT)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA / "files")
    with archive.open("rb") as f:
        sha256 = hashlib.file_digest(f, "sha256").hexdigest()
    readme = (DATA / "files/readme.txt").read_text(encoding="utf-8-sig")
    row = [URL, PAGE_URL, sha256, archive.stat().st_size, datetime.now(UTC), map_updated_on(readme)]
    with duckdb.connect() as conn:
        conn.execute(
            "CREATE TABLE f (source_url VARCHAR, page_url VARCHAR, sha256 VARCHAR, bytes BIGINT,"
            " retrieved_at TIMESTAMPTZ, map_updated_date DATE)"
        )
        conn.execute("INSERT INTO f VALUES (?, ?, ?, ?, ?, ?)", row)
        conn.execute(f"COPY f TO '{DATA / 'source_file.parquet'}' (FORMAT parquet)")
