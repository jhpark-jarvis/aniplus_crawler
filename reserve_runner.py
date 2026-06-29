from __future__ import annotations

import logging
import time

import pandas as pd
from seleniumwire import webdriver

from config import DATA_DIR, RESERVE_OUTPUT_PREFIX
from core import to_goods_dataframe, wait_for_json_response

logger = logging.getLogger(__name__)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    driver = webdriver.Chrome()
    try:
        logger.info("Fetching reserve goods list")
        driver.get("https://shop.aniplustv.com/reserve")
        payloads = []
        for page in (1, 2):
            response_target = (
                f"goods?page={page}&perPage=48&sort=RECENT&filter[reserveFlag]=true&filter[saleFlag]=true"
            )
            payloads.append(wait_for_json_response(driver, response_target))
            logger.info("Fetched page %s", page)

        data_df = pd.concat([to_goods_dataframe(payload) for payload in payloads], ignore_index=True)
        output_path = DATA_DIR / f"{RESERVE_OUTPUT_PREFIX}.csv"
        data_df.to_csv(output_path, index=False, encoding="utf-8-sig")
        logger.info("Saved reserve goods to %s", output_path)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
