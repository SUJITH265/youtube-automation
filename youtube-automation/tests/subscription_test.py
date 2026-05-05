from pages.youtube_page import YouTubePage
import time


def test_subscription_signin(setup):
    driver = setup
    yt = YouTubePage(driver)

    yt.open_youtube()
    time.sleep(5)
    yt.click_subscriptions()

    assert yt.is_sign_in_present(), "Sign in button is NOT visible"