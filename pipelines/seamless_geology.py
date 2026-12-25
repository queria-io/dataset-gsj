"""20万分の1日本シームレス地質図V2 の全国一括シェープファイルを取得する。"""

import re
import shutil
import zipfile
from pathlib import Path

import duckdb

from shared.fetch import fetch_file

URL = "https://cdn.gsj.jp/seamless/download/seamlessV2.zip"
PAGE_URL = "https://gbank.gsj.jp/seamless/use.html"
USER_AGENT = "queria-dataset-gsj"
DATA = Path("data/seamless_geology")
# 同じ URL で差し替わるので、取得した zip を fdl push がアセットとして残す
ASSETS = Path("data/assets")


def map_updated_on(readme: str) -> str:
    year, month, day = re.search(r"地質図更新日\s*(\d+)年(\d+)月(\d+)日", readme).groups()
    return f"{year}-{int(month):02}-{int(day):02}"


def fetch_seamless_geology() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    archive = DATA / "seamlessV2.zip"
    source = fetch_file(URL, archive, user_agent=USER_AGENT)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA / "files")
    ASSETS.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(archive, ASSETS / f"{source['sha256']}.zip")
    readme = (DATA / "files/readme.txt").read_text(encoding="utf-8-sig")
    with duckdb.connect() as conn:
        conn.execute(
            "CREATE TABLE f (source_url VARCHAR, page_url VARCHAR, sha256 VARCHAR, bytes BIGINT, media_type VARCHAR,"
            " retrieved_at TIMESTAMPTZ, etag VARCHAR, last_modified VARCHAR, map_updated_date DATE)"
        )
        conn.execute(
            "INSERT INTO f VALUES ($url, $page_url, $sha256, $bytes, $media_type,"
            " $retrieved_at, $etag, $last_modified, $map_updated_date)",
            {**source, "page_url": PAGE_URL, "map_updated_date": map_updated_on(readme)},
        )
        conn.execute(f"COPY f TO '{DATA / 'source_file.parquet'}' (FORMAT parquet)")
