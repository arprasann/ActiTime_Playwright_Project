import pytest
# pytest = Testing tool, it runs our tests

import allure
# allure = For beautiful report with photos, videos

from pathlib import Path
# Path = To check if file exists or not, like video file

from playwright.sync_api import sync_playwright
# sync_playwright = To start and control browser like Chrome, Firefox

# ========================================================================
# PYTEST + PLAYWRIGHT TEST CONFIGURATION FILE - conftest.py
# This file runs automatically before every test.
# It does 4 jobs:
# 1. Takes options like browser, URL from user
# 2. Notes test result PASS / FAIL
# 3. Opens browser before test, closes after test
# 4. Takes photo / video if test fails and puts in report
# ========================================================================

# ----------------------------------------------------------------------------
# STEP 1: ADD COMMAND LINE OPTIONS
# Means - What options user can give while running pytest
# Example: pytest --browser=firefox --base-url=https://...
# ----------------------------------------------------------------------------
def pytest_addoption(parser):
    # This function adds new options to pytest command

    parser.addoption("--browser", default="chromium", help="Browser: chromium, firefox, webkit")
    # --browser = Which browser to open. Default is chromium (Chrome).
    # User can change to firefox or webkit (Safari engine).

    parser.addoption("--headed", action="store_true", help="Run in headed (visible) mode")
    # --headed = Show browser on screen. If user does NOT give this,
    # test runs in background (headless). store_true means True if given, False if not given.

    parser.addoption("--base-url", default="http://localhost/login.do", help="Base URL for tests")
    # --base-url = Starting website address. Default is http://localhost/login.do Actitime site.
    # User can give other site like --base-url=http://localhost/login.do

    parser.addoption("--video", default="retain-on-failure", help="Record video: on, off, retain-on-failure")
    # --video = When to record video.
    # on = Always record, off = Never record, retain-on-failure = Record but save only if test fails.

    parser.addoption("--screenshot", default="only-on-failure", help="Take screenshot: on, off, only-on-failure")
    # --screenshot = When to take photo.
    # on = Always, off = Never, only-on-failure = Photo only if test fails.

    parser.addoption("--tracing", default="retain-on-failure", help="Tracing: on, off, retain-on-failure")
    # --tracing = Tracing means full record of clicks, actions, network.
    # Same logic - save only if test fails.

# ----------------------------------------------------------------------------
# STEP 2: GET CONFIGURATION VALUE
# Means - Read value from command line first, if not given, read from pytest.ini
# ----------------------------------------------------------------------------
def get_config_value(config, option_name):
    # Helper function to get any option value

    # Try command-line first
    cmd_value = config.getoption(option_name)
    # getoption = Check what user typed in terminal, like --browser=firefox

    if cmd_value is not None:
        return cmd_value
    # If user gave value in command, use that and return. Command line is first priority.

    # Fallback to pytest.ini
    # If user did NOT give in command, check pytest.ini file
    if option_name == "headed":
        ini_value = config.getini(option_name)
        # getini = Read value from pytest.ini file
        return ini_value.lower() == "true" if isinstance(ini_value, str) else ini_value
        # headed is True / False, so convert text "true" to True, "false" to False
    else:
        return config.getini(option_name)
        # For other options like browser, video - directly return value from pytest.ini


def handle_dialog(dialog):
    # This will run automatically whenever any popup dialog appears
    print(f"[DIALOG] Popup appeared: {dialog.message} - Type: {dialog.type}")
    dialog.accept()  # Click OK / Accept
    print("[DIALOG] Dialog Accepted")


# ----------------------------------------------------------------------------
# STEP 3: HOOK TO TRACK TEST RESULTS - PASS / FAIL
# Hook means - Pytest calls this automatically after each test
# ----------------------------------------------------------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # This function runs after every test and notes result

    outcome = yield
    # yield = Wait for test to finish, then get result

    report = outcome.get_result()
    # get_result = Get report - whether test passed or failed

    setattr(item, f"rep_{report.when}", report)
    # Save report in test item, like rep_call = failed / passed
    # Later we will check this to decide - should we take photo / video?

# ----------------------------------------------------------------------------
# STEP 4: FIXTURE 1 - BROWSER CONTEXT SETUP
# Fixture means - Setup before test, Cleanup after test. Runs automatically.
# scope="function" means - New browser for every test, fresh start.
# ----------------------------------------------------------------------------
@pytest.fixture(scope="function")
def browser_context(request):
    # This fixture opens browser before test, closes after test

    # Read configuration values
    browser_name = get_config_value(request.config, "browser")
    # Which browser? chromium / firefox / webkit

    headed_flag = get_config_value(request.config, "headed")
    # Show browser or run in background? True = Show, False = Background

    video_option = get_config_value(request.config, "video")
    # Video setting - on / off / retain-on-failure

    print(f"[OK] Starting browser: {browser_name}")
    # Print in terminal - which browser is starting

    print(f"[OK] Headless mode: {not headed_flag} (headed={headed_flag})")
    # Print - headless means background. If headed is False, headless is True.

    # Start Playwright
    playwright = sync_playwright().start()
    # Start Playwright engine - this controls browser

    # Launch the specified browser
    if browser_name.lower() == "chromium":
        browser = playwright.chromium.launch(headless=not headed_flag)
        # Open Chromium browser. headless = opposite of headed.
        # If headed is True, headless is False, so browser will show.

    elif browser_name.lower() == "firefox":
        browser = playwright.firefox.launch(headless=not headed_flag)
        # Open Firefox browser

    elif browser_name.lower() == "webkit":
        browser = playwright.webkit.launch(headless=not headed_flag)
        # Open Webkit browser (Safari engine)

    else:
        raise ValueError(f"[FAIL] Unsupported browser: {browser_name}")
        # If user types wrong browser name like "opera", stop and show error

    # Create a browser context (optionally with video recording)
    # Context means - One separate browser window with cookies, storage, like one user
    if video_option in ["on", "retain-on-failure"]:
        context = browser.new_context(record_video_dir="reports/videos")
        # If video is ON, create context with video recording, save in reports/videos

    else:
        context = browser.new_context()
        # If video is OFF, create normal context without recording

    # Yield the context for use in tests
    yield context
    # yield = Give this browser to test. Test will use it. Pause here till test finishes.

    # Clean up after the test
    print("[CLEANUP] Closing browser context and stopping Playwright...")
    context.close()
    # Close browser window

    browser.close()
    # Close browser

    playwright.stop()
    # Stop Playwright engine

# ----------------------------------------------------------------------------
# STEP 5: FIXTURE 2 - PAGE CREATION AND TEST ARTIFACT MANAGEMENT
# This fixture creates a new page, opens website, and after test,
# takes photo / video / trace if test failed.
# ----------------------------------------------------------------------------
@pytest.fixture(scope="function")
def page(request, browser_context):
    # page fixture needs browser_context fixture first. So browser opens first, then page.

    # Read test configuration
    base_url = get_config_value(request.config, "base_url")
    # Website address

    screenshot_option = get_config_value(request.config, "screenshot")
    # Photo setting

    tracing_option = get_config_value(request.config, "tracing")
    # Tracing setting

    video_option = get_config_value(request.config, "video")
    # Video setting

    print(f"[INFO] Navigating to: {base_url}")
    # Print which site we are opening

    # Start tracing if enabled
    if tracing_option in ["on", "retain-on-failure"]:
        print("[TRACE] Tracing enabled - capturing screenshots and actions")
        browser_context.tracing.start(screenshots=True, snapshots=True, sources=True)
        # Start tracing - record screenshots, page snapshot, and source code of page

    # Create and navigate to base URL
    page = browser_context.new_page()
    # Create new tab / page in browser

    # ----  Dialog handler for ALL tests ----
    page.on("dialog", handle_dialog)
    # Now any alert / confirm / prompt in any test will auto Accept

    page.goto(base_url)
    # Go to website, like opening Actitime site

    # Yield the page to the test
    yield page
    # Give page to test. Test will do clicks, typing here. Pause till test finishes.

    # ------------------------------------------------------------------------
    # After the test: manage artifacts (screenshots, videos, traces)
    # Artifacts means - Proof files: photo, video, trace
    # ------------------------------------------------------------------------
    test_name = request.node.name
    # Get test name, like test_login

    test_failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    # Check - Did test fail? We saved this in STEP 3.
    # If rep_call.failed is True, test_failed = True, else False.

    print(f"[RESULT] Test '{test_name}' result: {'[FAIL]' if test_failed else '[PASS]'}")
    # Print result in terminal

    # Save and attach trace
    if tracing_option in ["on", "retain-on-failure"]:
        trace_path = f"reports/traces/{test_name}_trace.zip"
        # Where to save trace file, like reports/traces/test_login_trace.zip

        browser_context.tracing.stop(path=trace_path)
        # Stop tracing and save file

        print(f"[SAVE] Trace saved: {trace_path}")
        # Print saved path

        # Attach trace to Allure report if test failed
        # Currently ZIP file is not supported to attach in Allure reports
        # So this part is commented OFF. We keep file in folder only.
        # if test_failed:
        #     allure.attach.file(...)

    # Take screenshot if test failed
    if test_failed and screenshot_option in ["on", "only-on-failure"]:
        # Only if test FAILED and screenshot setting allows
        screenshot_path = f"reports/screenshots/{test_name}.png"
        # Path to save photo

        page.screenshot(path=screenshot_path)
        # Take photo of screen and save

        print(f"[SAVE] Screenshot saved: {screenshot_path}")

        # Attach to Allure report
        allure.attach.file(
            screenshot_path,
            name=f"{test_name}_screenshot",
            attachment_type=allure.attachment_type.PNG
        )
        # Attach photo to Allure report, so we can see photo in report

        print("[ATTACH] Screenshot attached to Allure report")

    # Attach video if available and test failed
    if test_failed and video_option in ["on", "retain-on-failure"]:
        # Only if test FAILED and video setting allows
        video_path = page.video.path() if page.video else None
        # Get video file path. If no video, None.

        if video_path and Path(video_path).exists():
            # Check - Does video file really exist?
            allure.attach.file(
                video_path,
                name=f"{test_name}_video",
                attachment_type=allure.attachment_type.WEBM
            )
            # Attach video to Allure report

            print("[ATTACH] Video attached to Allure report")



