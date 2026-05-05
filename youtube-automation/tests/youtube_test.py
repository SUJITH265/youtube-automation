from pages.youtube_page import YouTubePage
import pytest



@pytest.mark.regression
def test_search_youtube(setup):
    driver = setup
    yt = YouTubePage(driver)

    yt.open_youtube()
    yt.search_movie("chathrapathi")
    driver.quit()


@pytest.mark.smoke
def test_verify_you_options(setup):
    driver = setup
    yt = YouTubePage(driver)
    yt.open_youtube()
    yt.click_you()
    yt.is_enjoy_text_present()
    driver.quit()

@pytest.mark.regression
def test_verify_you_options(setup):
    driver = setup
    yt = YouTubePage(driver)
    yt.open_youtube()
    yt.click_you()
    yt.is_enjoy_text_present()
    driver.quit()

@pytest.mark.regression
def test_verify_music_button(setup):
    driver = setup
    yt = YouTubePage(driver)
    yt.open_youtube()
    yt.Music_button_present()
    driver.quit()