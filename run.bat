@echo off
setlocal
cd /d "%~dp0"
python aniplus_original_goods_crawler.py
python aniplus_reserve_goods_crawler.py
endlocal

