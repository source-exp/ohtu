*** Settings ***
Library     Browser

Suite Setup    New Browser    chromium    headless=True
Suite Teardown    Close Browser

*** Test Cases ***
Front Page Opens
    New Page    http://127.0.0.1:8080
    Get Text    h1    ==    Kivi-paperi-sakset

Human Game Records A Round
    New Page    http://127.0.0.1:8080
    Select Options By    id=mode    value    human
    Click    text=Aloita uusi peli
    Check Checkbox    input[name="eka_move"][value="k"]
    Check Checkbox    input[name="toka_move"][value="s"]
    Click    text=Pelaa kierros
    Get Text    id=last    ==    Ensimmäinen pelaaja voitti kierroksen
