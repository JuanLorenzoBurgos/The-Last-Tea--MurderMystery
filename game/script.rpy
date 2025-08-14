## --- Image declarations ---
image bg_study = "images/bg_study.png"
image bg_garden = "images/bg_garden.png"
image bg_library = "images/bg_library.png"
image bg_kitchen = "images/bg_kitchen.png"

image detective_neutral = "images/detective_neutral.png"
image margaret_neutral = "images/margaret_neutral.png"
image margaret_shocked = "images/margaret_shocked.png"
image margaret_angry = "images/margaret_angry.png"
image thomas_neutral = "images/thomas_neutral.png"
image clara_neutral = "images/clara_neutral.png"

image cup_idle = "images/cup_idle.png"
image cup_hover = "images/cup_hover.png"
image letter_idle = "images/letter_idle.png"
image letter_hover = "images/letter_hover.png"
image watch_idle = "images/watch_idle.png"
image watch_hover = "images/watch_hover.png"
image poison_idle = "images/poison_idle.png"
image poison_hover = "images/poison_hover.png"

## --- Characters ---
define d = Character("Detective", color="#d1b280", window_left_padding=120)
define a = Character("Aunt Margaret", color="#c28f8f")
define s = Character("Thomas", color="#8fc2a1")
define m = Character("Clara", color="#8faac2")
define n = Character(None, kind=nvl)

## --- Variables ---
default interviewed = []
default clues = []
default clue_found = False           # contradiction from Margaret interview
default clue_popup_text = ""

## --- Transforms ---
transform shake:
    linear 0.05 xoffset 10
    linear 0.05 xoffset -10
    linear 0.05 xoffset 0

## --- Popup screen (overlay toast for new clue) ---
screen clue_popup():
    if clue_popup_text != "":
        frame:
            style "clue_popup_frame"
            xalign 0.5
            yalign 0.05
            text "[clue_popup_text]" color "#3b2f2f" size 26 xalign 0.5

## --- Clue Review Screen ---
screen review_clues():
    tag menu
    frame:
        style "clue_review_frame"
        vbox:
            text "Collected Clues" style "clue_review_title"
            if clues:
                viewport:
                    draggable True
                    mousewheel True
                    vbox:
                        for clue in clues:
                            text "- [clue]" style "clue_review_item"
            else:
                text "No clues yet." style "clue_review_empty"
            textbutton "Back" action Return() style "interview_button"

## --- Interview UI (overlay button) ---
screen interview_ui():
    frame:
        background None
        xalign 0.95
        yalign 0.05
        vbox:
            textbutton "Review Clues" action ShowMenu("review_clues") style "interview_button"

style interview_button is default:
    background "#0008"
    padding (10, 5)
    xminimum 150

## --- Styles (used by screens) ---
style clue_popup_frame is default:
    background Frame("images/vintage_paper.png", 20, 20)
    padding (15, 15)
    xalign 0.5
    yalign 0.05
    xminimum 300
    yminimum 80
    outlines [ (2, "#3b2f2f", 0, 0) ]

style clue_review_frame is default:
    background Frame("images/notebook_paper.png", 20, 20)
    padding (30, 30)
    xalign 0.5
    yalign 0.5
    xminimum 800
    yminimum 500
    outlines [ (1, "#00000040", 0, 0) ]

style clue_review_title is default:
    font "fonts/Journal.TTF"
    size 36
    color "#3a2f1d"
    outlines []

style clue_review_item is default:
    font "fonts/Journal.TTF"
    size 28
    color "#3a2f1d"
    outlines []

style clue_review_empty is default:
    font "fonts/Journal.TTF"
    size 26
    color "#6b5e4a"
    outlines []

## --- Start ---
label start:
    play music "audio/suspense_theme.mp3" fadein 1.0

    scene bg_study
    show detective_neutral at left
    with fade

    d "Lord Harrington... dead, teacup in hand."
    d "Poison seems likely. Time to examine the study and gather evidence."
    d "There are several objects that might tell us more."

    # Enter investigation; no 'Done' button—player must find all items.
    call screen investigation
    jump after_investigation

## --- Investigation Screen ---
screen investigation():
    add "images/bg_study.png"

    text "Investigation — Click objects to examine":
        xalign 0.5
        yalign 0.0
        yoffset 20

    # Items positioned closer to the ground for 1280x720
    imagebutton:
        idle "images/cup_idle.png"
        hover "images/cup_hover.png"
        xpos 120 ypos 450
        focus_mask True
        action Jump("cup_clue")

    imagebutton:
        idle "images/letter_idle.png"
        hover "images/letter_hover.png"
        xpos 420 ypos 420
        focus_mask True
        action Jump("letter_clue")

    imagebutton:
        idle "images/watch_idle.png"
        hover "images/watch_hover.png"
        xpos 720 ypos 440
        focus_mask True
        action Jump("watch_clue")

    imagebutton:
        idle "images/poison_idle.png"
        hover "images/poison_hover.png"
        xpos 980 ypos 460
        focus_mask True
        action Jump("poison_clue")

    # Optional helper
    textbutton "Review Clues" xpos 30 ypos 30 action ShowMenu("review_clues")

    use clue_popup

## --- Helper to show a toast for a moment ---
python early:
    def show_clue_toast(msg, secs=1.3):
        store.clue_popup_text = msg
        renpy.show_screen("clue_popup")
        renpy.pause(secs, hard=True)
        store.clue_popup_text = ""
        renpy.hide_screen("clue_popup")

## --- Clue labels ---
label cup_clue:
    scene bg_study with dissolve
    show detective_neutral at left
    d "A shattered teacup by the chair. It might indicate a struggle — or simply an accident."
    if "Broken teacup" not in clues:
        $ clues.append("Broken teacup")
        $ show_clue_toast("Clue added: Broken teacup")
    if len(clues) >= 4:
        jump after_investigation
    else:
        call screen investigation
    return

label letter_clue:
    scene bg_study with dissolve
    show detective_neutral at left
    d "A torn letter, stained slightly. It reads 'Meet me in the garden at four.' Signed 'Thomas'."
    d "This could place Thomas at the scene... or someone could be framing him."
    if "Letter implicating Thomas" not in clues:
        $ clues.append("Letter implicating Thomas")
        $ show_clue_toast("Clue added: Letter implicating Thomas")
    if len(clues) >= 4:
        jump after_investigation
    else:
        call screen investigation
    return

label watch_clue:
    scene bg_study with dissolve
    show detective_neutral at left
    d "A pocket watch lies stopped on the desk. The hands are frozen at 4:30."
    d "That strongly suggests the time of death was around half past four."
    if "Watch stopped at 4:30" not in clues:
        $ clues.append("Watch stopped at 4:30")
        $ show_clue_toast("Clue added: Watch stopped at 4:30")
    if len(clues) >= 4:
        jump after_investigation
    else:
        call screen investigation
    return

label poison_clue:
    scene bg_study with dissolve
    show detective_neutral at left
    d "A small bottle labelled 'arsenic'. The cork is dusty — it hasn't been opened recently."
    d "It might belong to an old remedy box rather than being the murder weapon."
    if "Old arsenic bottle" not in clues:
        $ clues.append("Old arsenic bottle")
        $ show_clue_toast("Clue added: Old arsenic bottle")
    if len(clues) >= 4:
        jump after_investigation
    else:
        call screen investigation
    return

label after_investigation:
    scene bg_study with fade
    show detective_neutral at left
    d "I've examined the study. Time to question the household."
    jump interview_menu

## --- Interviews ---
label interview_menu:
    # If no one remains, skip the menu entirely to avoid empty-menu errors.
    $ remaining = 0
    if "margaret" not in interviewed:
        $ remaining += 1
    if "thomas" not in interviewed:
        $ remaining += 1
    if "clara" not in interviewed:
        $ remaining += 1

    if remaining == 0:
        jump review_clues_phase

    d "Whom will you speak to?"

    menu:
        "Aunt Margaret" if "margaret" not in interviewed:
            $ interviewed.append("margaret")
            jump margaret

        "Thomas" if "thomas" not in interviewed:
            $ interviewed.append("thomas")
            jump thomas

        "Clara" if "clara" not in interviewed:
            $ interviewed.append("clara")
            jump clara

        "Finish interviews":
            jump review_clues_phase

label margaret:
    show screen interview_ui
    scene bg_garden with fade
    show margaret_neutral at right
    a "Detective... how could this happen?"
    d "I need the truth, Margaret."
    show margaret_shocked at right
    a "I... I heard the clock chime five, and then Clara screamed."
    d "(But the watch in the study stopped at 4:30. Her account doesn't fit.)"
    $ clue_found = True
    hide screen interview_ui
    jump interview_menu

label thomas:
    show screen interview_ui
    scene bg_library with fade
    show thomas_neutral at left
    s "I was in the library, going over Father's will. We had disagreements, yes, but murder? Impossible."
    s "The note? I never wrote such a message. I wouldn't sign my name and meet in secret."
    hide screen interview_ui
    jump interview_menu

label clara:
    show screen interview_ui
    scene bg_kitchen with fade
    show clara_neutral at right
    m "I served his tea at half past four, as I always do. He complained of nothing when I left the room."
    m "I was polishing silver when the scream came. Aunt Margaret shouted — she found him."
    hide screen interview_ui
    jump interview_menu

## --- Review clues phase ---
label review_clues_phase:
    scene bg_study with fade
    show detective_neutral at left
    d "I've got the clues and everyone's statements."
    call screen review_clues
    d "Who do I accuse?"

    menu:
        "Accuse Aunt Margaret":
            jump accuse_margaret
        "Accuse Thomas":
            jump accuse_thomas
        "Accuse Clara":
            jump accuse_clara

## --- Accusations and endings ---
label accuse_margaret:
    if clue_found:
        scene bg_study with dissolve
        show margaret_shocked at right
        with dissolve
        d "Your account is inconsistent, Margaret. You said you heard the five o'clock chime — but the watch stopped at 4:30."
        show margaret_angry at right
        with hpunch
        a "I... I only wanted him to stop hurting people. I couldn't bear it any longer."
        d "The evidence and your deception point to you."
        jump ending
    else:
        scene bg_study with dissolve
        d "Margaret! You are the murderer!"
        a "Nonsense! You have no evidence."
        n "You accused on suspicion alone. Without the contradiction, the case collapses."
        jump fail

label accuse_thomas:
    if "Letter implicating Thomas" in clues and not clue_found:
        scene bg_study with dissolve
        d "The letter ties Thomas to a secret meeting at four. That looks damning."
        s "It's a forgery! But I cannot prove it now."
        n "You were convinced by planted evidence. The wrong man is accused."
        jump fail
    else:
        scene bg_study with dissolve
        d "Thomas, you are the murderer!"
        s "I was in the library... I didn't do it."
        n "No firm proof. The accusation fails."
        jump fail

label accuse_clara:
    scene bg_study with dissolve
    d "Clara, you poisoned him!"
    m "No! I served his tea and left. I wouldn't do such a thing."
    n "The evidence doesn't support the claim; the killer remains at large."
    jump fail

label fail:
    scene bg_study with fade
    stop music fadeout 2.0
    n "Without proof, justice is not served. The real culprit slips away."
    return

label ending:
    scene bg_study with fade
    stop music fadeout 2.0
    n "The truth is out. The household will be shaken by the revelation, but order returns — for now."
    return
