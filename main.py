"""産総研地質調査総合センターのデータを取得して、dbt でビルドする。"""

import logging
import sys

from dbt.cli.main import dbtRunner

from pipelines.seamless_geology import fetch_seamless_geology


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", force=True)
    fetch_seamless_geology()
    if not dbtRunner().invoke(["build"]).success:
        sys.exit(1)


if __name__ == "__main__":
    main()
