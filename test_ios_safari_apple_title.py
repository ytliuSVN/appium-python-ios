
from appium import webdriver
from appium.options.ios import XCUITestOptions

APPIUM_SERVER_URL = "http://127.0.0.1:4723"

# 1. 建立 iOS 測試設定物件
options = XCUITestOptions()

options.platform_name = "iOS"               # 作業系統平台

# Device Settings & UDID（Unique Device Identifier）
options.device_name = "iPhone 16"           # 裝置名稱
options.udid = "00008140-00192DD91AEB001C"  # xcrun xctrace list devices

options.automation_name = "XCUITest"        # 自動化引擎

# 使用 iPhone Safari
options.browser_name = "Safari"             # 設定要開啟的瀏覽器

# 語系設定
options.language = "en"                     # zh-Hant
options.locale = "en_US"                    # zh_TW

# 2. 連接 Appium Server，要求建立一個自動化測試 Session
driver = webdriver.Remote(
    APPIUM_SERVER_URL,
    options=options
)

try:
    # 3. 開啟 Apple 官網
    driver.get("https://www.apple.com")

    # 4. 取得目前網頁標題
    title = driver.title

    print(f"目前網頁標題：{title}")

    # 5. 驗證測試結果 "", None 都會被視為 False 失敗
    assert title, "網頁標題為空！"

    print("Test Succeeded!")

finally:
    # 6. 結束測試 Session
    driver.quit()
