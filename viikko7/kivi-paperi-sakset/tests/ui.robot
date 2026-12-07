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
    Play Human Round    k    s
    Get Text    id=last    ==    Ensimmäinen pelaaja voitti kierroksen

Easy AI Plays A Round
    New Page    http://127.0.0.1:8080
    Select Options By    id=mode    value    easy
    Click    text=Aloita uusi peli
    Click    input[name="eka_move"][value="k"]
    Click    text=Pelaa kierros
    Get Text    id=computer_move    ==    Tietokone valitsi: p

Hard AI Plays A Round
    New Page    http://127.0.0.1:8080
    Select Options By    id=mode    value    hard
    Click    text=Aloita uusi peli
    Click    input[name="eka_move"][value="p"]
    Click    text=Pelaa kierros
    Get Text    id=computer_move    ==    Tietokone valitsi: k

Game Continues Until Two Point Lead
    New Page    http://127.0.0.1:8080
    Select Options By    id=mode    value    human
    Click    text=Aloita uusi peli
    Play Human Round    k    s
    Play Human Round    k    p
    Play Human Round    k    s
    Play Human Round    k    p
    Play Human Round    k    s
    Get Text    .status    contains    Pelitilanne: 3 - 2
    Play Human Round    k    s
    Get Text    id=winner    ==    Ensimmäinen pelaaja voitti!

*** Keywords ***
Play Human Round
    [Arguments]    ${eka}    ${toka}
    Click    input[name="eka_move"][value="${eka}"]
    Click    input[name="toka_move"][value="${toka}"]
    Click    text=Pelaa kierros
