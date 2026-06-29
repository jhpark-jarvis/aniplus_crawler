from __future__ import annotations

import time
from pathlib import Path

import pandas as pd
from seleniumwire import webdriver

from config import DATA_DIR, ORIGIN_CODES, ORIGIN_OUTPUT_PREFIX
from core import save_assets, to_goods_dataframe, wait_for_json_response


def run(code: int) -> None:
    driver = webdriver.Chrome()
    try:
        url = f"https://shop.aniplustv.com/exhibition/{code}"
        response_target = (
            f"goods?page=1&perPage=48&sort=RECENT&filter[saleFlag]=true"
            f"&filter[ogFlag]=false&filter[contentIdx]={code}"
        )
        driver.get(url)
        payload = wait_for_json_response(driver, response_target)
        data_df = to_goods_dataframe(payload)

        detail_img_data = []
        detail_info_data = []

        for row in data_df.itertuples(index=False):
            item_id = int(row.goodSerial)
            driver.get(f"https://shop.aniplustv.com/item/{item_id}")
            time.sleep(0.5)
            images, detail_text = save_assets(driver, item_id, row.thumImg, DATA_DIR)
            detail_img_data.extend(images)
            detail_info_data.append({"goodSerial": item_id, "pro_detail": detail_text})

        detail_img_df = pd.DataFrame(detail_img_data)
        detail_info_df = pd.DataFrame(detail_info_data)
        combined_df = pd.merge(data_df, detail_info_df, on="goodSerial", how="inner")

        combined_df.to_csv(DATA_DIR / f"{ORIGIN_OUTPUT_PREFIX}_{code}.csv", index=False, encoding="utf-8-sig")
        detail_img_df.to_csv(DATA_DIR / f"{ORIGIN_OUTPUT_PREFIX}_{code}_detail_img.csv", index=False, encoding="utf-8-sig")
    finally:
        driver.quit()


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for code in ORIGIN_CODES:
        run(code)


if __name__ == "__main__":
    main()
