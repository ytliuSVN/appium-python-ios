import base64
from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait

APPIUM_SERVER_URL = "http://127.0.0.1:4723"

# 1. 建立 iOS 測試設定
options = XCUITestOptions()

options.platform_name = "iOS"
options.device_name = "iPhone"
options.udid = "00008140-00192DD91AEB001C"
options.automation_name = "XCUITest"

# 開啟 iPhone 設定 App
options.bundle_id = "com.apple.Preferences"

# 2. 連接 Appium Server，要求建立一個自動化測試 Session
driver = webdriver.Remote(
    APPIUM_SERVER_URL,
    options=options
)

try:
    print("Appium connected!")

    # 開始錄製 iPhone 真機螢幕
    driver.start_recording_screen()

    # 3. 等待並尋找「一般」按鈕
    def find_general_button(driver):
        for label in ["一般", "General"]:
            elements = driver.find_elements(
                AppiumBy.XPATH,
                f"//*[@label='{label}']"
            )

            if elements:
                return elements[0]

        return False

    general_button = WebDriverWait(driver, 10).until(
        find_general_button
    )

    # 4. 點擊「一般」
    general_button.click()

    print("Clicked General!")

    # 5. 等待並尋找「關於本機」按鈕
    def find_about_button(driver):
        for label in ["關於本機", "About"]:
            elements = driver.find_elements(
                AppiumBy.XPATH,
                f"//*[@label='{label}']"
            )

            if elements:
                return elements[0]

        return False

    about_button = WebDriverWait(driver, 10).until(
        find_about_button
    )

    # 6. 點擊「關於本機」
    about_button.click()

    print("Clicked About!")

    # 7. 驗證是否成功進入關於本機頁面
    ios_version = WebDriverWait(driver, 10).until(
        # 匿名函式 lambda
        lambda d: d.find_element(
            AppiumBy.XPATH,
            "//*[contains(@label, 'iOS 版本') or contains(@label, 'iOS Version')]"
        )
    )

    # 斷言 ios_version 是否顯示，如果沒有顯示，則拋出異常
    assert ios_version.is_displayed(), "Failed to open About settings!"

    print("Test Succeeded!")

finally:
    # 停止錄影
    video = driver.stop_recording_screen()

    # 儲存 MP4, wb 覆蓋原有檔案
    with open("test_settings.mp4", "wb") as f:
        f.write(base64.b64decode(video))

    # 8. 結束 Session
    driver.quit()
