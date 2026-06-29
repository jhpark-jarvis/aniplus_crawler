from __future__ import annotations

import json
import time
from pathlib import Path

import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from urllib.request import urlretrieve

DROP_COLUMNS = [
    "goodCode", "goodsType", "dcPrice", "dcRate", "saleType",
    "saleStart", "saleEnd", "saleActive", "active", "soldout",
    "groupCode", "groupName", "groupImg", "optionName",
    "groupMinPrice", "groupMaxPrice", "isNew", "isLast",
    "saleCount", "seriesTags", "characterTags",
]


def wait_for_json_response(driver, response_target: str, timeout: int = 10) -> dict:
    WebDriverWait(driver, timeout).until(
        lambda d: any(
            request.response
            and "application/json" in request.response.headers.get("Content-Type", "")
            and response_target in request.url
            for request in driver.requests
        )
    )
    for request in driver.requests:
        if request.response and "application/json" in request.response.headers.get("Content-Type", ""):
            if response_target in request.url:
                return json.loads(request.response.body.decode("utf-8"))
    raise RuntimeError(f"JSON response not found: {response_target}")


def to_goods_dataframe(payload: dict) -> pd.DataFrame:
    frame = pd.DataFrame(payload["list"])
    frame = frame.drop(columns=[col for col in DROP_COLUMNS if col in frame.columns])
    frame.columns = [
        "goodSerial", "title", "price", "relDT",
        "thumImg", "ani_title", "tmpcategory", "brand",
    ]
    return frame


def save_assets(driver, item_id: int, thumb_name: str, output_dir: Path) -> tuple[list[dict], str]:
    thumbnail_xpath = '//*[@id="no_container"]/div[1]/div[1]/div[1]/div/img'
    driver.find_element(By.XPATH, '//*[@id="no_container"]/div[1]/div[1]/div[1]/div/button').click()

    time.sleep(0.25)
    detail_xpath = '//*[@id="detail_menu01"]/div'
    detail_images = driver.find_elements(By.XPATH, f"{detail_xpath}//img")
    image_srcs = [img.get_attribute("src") for img in detail_images]

    product_detail_info = driver.find_element(By.CLASS_NAME, "explain").text
    thumbnail_src = driver.find_element(By.XPATH, thumbnail_xpath).get_attribute("src")
    urlretrieve(thumbnail_src, str(output_dir / thumb_name))

    detail_img_rows: list[dict] = []
    for count, image_src in enumerate(image_srcs):
        file_name = f"{item_id}_{count}.png"
        urlretrieve(image_src, str(output_dir / file_name))
        detail_img_rows.append({"goodSerial": item_id, "detailImg": file_name})

    return detail_img_rows, product_detail_info
