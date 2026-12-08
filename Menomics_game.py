
import pygame as pg
import pygame_gui as pui
import numpy as np
from pathlib import Path # For pathing in folder
import json # For saving and loading deck data
import random
import math




# Menu screen ______________________________________________________________________________________________________________________________________________
def menu_screen(screen, scale, events, selected, logo_o):
    cur_width, cur_height = screen.get_size()

    # Shapes and buttons ----------------------------------------------------------------
    rect_width = int(200 * scale)                          # Width
    rect_height = int(60 * scale)                          # Height
    gap = int(20 * scale)                                  # Creates gap

    play_rect = pg.Rect(0, 0, rect_width, rect_height)     # Play rectangle
    settings_rect = pg.Rect(0, 0, rect_width, rect_height) # Settings rectangle

    # Buttons in the middle of the window
    play_rect.center = (cur_width // 2, cur_height // 2 - (rect_height + gap) // 2) # Sets where the center of the rectangle is for play rectangle

    settings_rect.center = (cur_width // 2, cur_height // 2 + (rect_height + gap) // 2) # Sets where the center of the rectangle is for settings rectangle

    buttons = {"Play": play_rect, "Settings": settings_rect} # Dictionary of buttons

    next_screen = "menu"                                   # Screen to display after processing clicks

    # Events ---------------------------------------------------------------------------
    # Button clicks
    for event in events:
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                for name, rect in buttons.items():   # name = "Play" or "Settings" whilst rect is the actual rectangle play_rect or settings_rect
                    if rect.collidepoint(event.pos):
                        selected = name

                        # Changes screen based on which button is clicked
                        if name == "Play":
                            next_screen = "game_select"
                        elif name == "Settings":
                            next_screen = "settings"

    # Font -----------------------------------------------------
    font = pg.font.SysFont("Arial", max(12, int(26 * scale)))


    # Logo -----------------------------------------------------------
    logo_max_width = max(1, int(450 * scale))   # Maximum logo width
    logo_max_height = max(1, int(250 * scale))  # Maximum logo height

    # Scale image keeping ratio
    logo_scale = min(logo_max_width / logo_o.get_width(), logo_max_height / logo_o.get_height())

    logo_width = max(1, int(logo_o.get_width() * logo_scale))
    logo_height = max(1, int(logo_o.get_height() * logo_scale))

    # Resize logo
    logo = pg.transform.smoothscale(logo_o, (logo_width, logo_height))

    # Center logo above Play button
    logo_rect = logo.get_rect()
    logo_rect.midbottom = (cur_width // 2, play_rect.top - int(35 * scale))

    # Draw logo
    screen.blit(logo, logo_rect)


    # Draw buttons -----------------------------------------------------------------------
    for name, rect in buttons.items(): # Draws both buttons
        active = selected == name

        if active:                  # If button clicked (active) then it becomes white
            bg_color = "white"
            text_color = "black"
        else:                       # Normal button is grey
            bg_color = (55, 55, 55) # Grey
            text_color = "white"

        # Draw button shape
        pg.draw.rect(screen, bg_color, rect, border_radius=0)

        # Draw border when selected
        if active:
            pg.draw.rect(screen, "black", rect, width=max(1, int(3 * scale)), border_radius=0)

        # Draw centered button text
        text = font.render(name, True, text_color)    # .render() - string to img, True - antialiasing (smooth edges)
        text_rect = text.get_rect(center=rect.center) # Centers text block
        screen.blit(text, text_rect)                  # Draws text

    return next_screen, selected                      # Sends updated variables back to GUI()












# Game select screen ______________________________________________________________________________________________________________________________________________
def game_select_screen(screen, scale, events, selected_game):

    cur_width, cur_height = screen.get_size()

    # Title -----------------------------------------------------------------
    title_font = pg.font.SysFont("Arial", max(18, int(38 * scale)))
    title = title_font.render("Game select", True, "black")
    title_rect = title.get_rect(midtop=(cur_width // 2, int(55 * scale)))
    screen.blit(title, title_rect)

    # Shapes and buttons ----------------------------------------------------
    button_width = int(260 * scale)
    button_height = int(120 * scale)
    gap = int(30 * scale)

    catch_rect = pg.Rect(0, 0, button_width, button_height)     # Catch rectangle
    slingshot_rect = pg.Rect(0, 0, button_width, button_height) # Slingshot rectangle
    deck_rect = pg.Rect(0, 0, button_width, button_height)      # Deck rectangle

    # Buttons next to each other in the middle of the window
    catch_rect.center = (cur_width // 2 - (button_width + gap) // 2, cur_height // 2)
    slingshot_rect.center = (cur_width // 2 + (button_width + gap) // 2, cur_height // 2)
    deck_rect.center = (cur_width // 2, cur_height // 2 + button_height + gap + int(15 * scale))

    buttons = {"Catch the falling words": catch_rect, "Slingshot": slingshot_rect, "Deck": deck_rect}

    next_screen = "game_select"

    # Events ----------------------------------------------------------------
    # Button clicks
    for event in events:

        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:

                for name, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        selected_game = name

                        # Changes screen based on which button is clicked
                        if name == "Catch the falling words":
                            next_screen = "catch_words"

                        elif name == "Slingshot":
                            next_screen = "slingshot"

                        elif name == "Deck":
                            next_screen = "deck_list"

        # Return to main menu when ESC is pressed
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                next_screen = "menu"

    # Font ------------------------------------------------------------------
    font = pg.font.SysFont("Arial", max(12, int(23 * scale)))

    # Draw buttons ----------------------------------------------------------
    for name, rect in buttons.items():

        active = selected_game == name

        if active:
            bg_color = "white"
            text_color = "black"
        else:
            bg_color = (55, 55, 55)
            text_color = "white"

        # Draw button shape
        pg.draw.rect(screen, bg_color, rect, border_radius=0)

        # Draw border when selected
        if active:
            pg.draw.rect(screen, "black", rect, width=max(1, int(3 * scale)), border_radius=0)

        # Draw centered button text
        if name == "Catch the falling words":
            lines = ["Catch the falling", "words"]    # Splits into two lines
        elif name == "Slingshot":
            lines = ["Slingshot"]
        elif name == "Deck":
            lines = ["Deck"]

        line_height = font.get_linesize()
        total_height = len(lines) * line_height

        for i, line in enumerate(lines):
            text = font.render(line, True, text_color)

            text_rect = text.get_rect(center=(rect.centerx, rect.centery - total_height // 2 + line_height // 2 + i * line_height))

            screen.blit(text, text_rect)

    return next_screen, selected_game












# General button drawing ______________________________________________________________________________________________________________________________________________
def draw_simple_button(screen, rect, label, scale, color=(55, 55, 55), text_color="white"):
    pg.draw.rect(screen, color, rect)

    font_size = max(10, int(20 * scale))
    font = pg.font.SysFont("Arial", font_size)

    # Adjust text size if the label is too long
    while font.size(str(label))[0] > rect.width - 10 and font_size > 9:
        font_size -= 1
        font = pg.font.SysFont("Arial", font_size)

    text = font.render(str(label), True, text_color)
    old_clip = screen.get_clip()
    screen.set_clip(old_clip.clip(rect))
    screen.blit(text, text.get_rect(center=rect.center))
    screen.set_clip(old_clip)


# Draw a word with a colored box ---------------------------------------------------------
def draw_word_box(screen, rect, word, scale, color=(0, 0, 0)):
    pg.draw.rect(screen, color, rect)

    font_size = max(10, int(21 * scale))
    font = pg.font.SysFont("Arial", font_size)

    while font.size(word)[0] > rect.width - 12 and font_size > 9:
        font_size -= 1
        font = pg.font.SysFont("Arial", font_size)

    text = font.render(word, True, "white")
    old_clip = screen.get_clip()
    screen.set_clip(old_clip.clip(rect))
    screen.blit(text, text.get_rect(center=rect.center))
    screen.set_clip(old_clip)












# Deck data ______________________________________________________________________________________________________________________________________________
def load_decks():
    deck_path = Path(__file__).parent / "deck_data.json"

    # Check whether the deck data file already exists
    if deck_path.exists():
        with open(deck_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    else:
        # Create an empty deck list if the file doesn't exist
        return []

    # Support multiple decks and previously saved single-deck data
    if isinstance(data, dict) and "decks" in data:
        decks = data["decks"]
    elif isinstance(data, dict) and "words" in data:
        decks = [data]
    else:
        raise ValueError("Invalid deck_data.json format")

    # Ensure every deck has a name, groups and words
    for deck in decks:
        deck.pop("id", None)
        deck.setdefault("deck_name", "")
        deck.setdefault("groups", ["Group 1"])
        deck.setdefault("words", [])

        if not deck["groups"]:
            deck["groups"] = ["Group 1"]

    return decks


# Save multiple decks --------------------------------------------------------------------
def save_decks(decks):
    deck_path = Path(__file__).parent / "deck_data.json"

    # Create file or overwrite existing data
    with open(deck_path, "w", encoding="utf-8") as file:
        json.dump({"decks": decks}, file, indent=4, ensure_ascii=False)


# Create editable copy of a deck ---------------------------------------------------------
def load_deck(deck=None):

    # Create new deck or copy an existing deck
    if deck is None:
        data = {"deck_name": "", "groups": ["Group 1"], "words": []}
        original_name = None
    else:
        data = {"deck_name": deck["deck_name"], "groups": [group for group in deck["groups"]], "words": [{"word": word["word"], "group": word["group"]} for word in deck["words"]]}
        original_name = deck["deck_name"]

    # Set up deck editor variables
    data["original_name"] = original_name
    data["groups"] = data.get("groups", []) or ["Group 1"]
    data["words"] = data.get("words", []) or [{"word": "", "group": "Group 1"}]
    data["count"] = "1"
    data["focus"] = None
    data["cursor"] = 0
    data["anchor"] = 0
    data["select_drag"] = False
    data["scroll"] = 0
    data["dropdown"] = None
    data["group_scroll"] = 0
    data["error"] = ""

    return data


# Clipboard functions -------------------------------------------------------------------
def clipboard_copy(value):
    try:
        pg.scrap.put_text(value)    # Copies text to clipboard
    except pg.error:
        pass


def clipboard_paste():
    try:
        return pg.scrap.get_text()  # Gets text from clipboard
    except pg.error:
        return ""


# Read or change the active text field ---------------------------------------------------
def deck_field(deck, new_value=None):
    focus = deck["focus"]

    if focus is None:
        return ""

    if focus == "deck_name":
        target, key = deck, "deck_name"
    elif focus == "count":
        target, key = deck, "count"
    else:
        target, key = deck["words"][focus[1]], "word"

    if new_value is not None:
        target[key] = new_value

    return target[key]


# Calculate horizontal text position ----------------------------------------------------
def deck_text_offset(rect, value, font, cursor):
    return min(0, rect.width - 14 - font.size(value[:cursor])[0])


# Find cursor position from mouse coordinates --------------------------------------------
def deck_cursor_at(rect, value, font, mouse_x, cursor):
    offset = deck_text_offset(rect, value, font, cursor)
    x = mouse_x - rect.left - 7 - offset

    return min(range(len(value) + 1), key=lambda i: abs(font.size(value[:i])[0] - x))


# Handle typing, selection, copying and pasting ------------------------------------------
def deck_key_input(deck, event):
    if deck["focus"] is None:
        return

    value = deck_field(deck)
    cursor = deck["cursor"]
    anchor = deck["anchor"]
    start, end = sorted((cursor, anchor))

    ctrl = bool(event.mod & pg.KMOD_CTRL)
    shift = bool(event.mod & pg.KMOD_SHIFT)

    # Replace selected text or insert text at cursor
    def insert_text(new_text):
        nonlocal value, cursor, anchor

        if deck["focus"] == "count":
            new_text = "".join(char for char in new_text if char.isdigit())
        else:
            new_text = new_text.replace("\r", " ").replace("\n", " ")

        value = value[:start] + new_text + value[end:]
        cursor = start + len(new_text)
        anchor = cursor

    # Keyboard shortcuts
    if ctrl and event.key == pg.K_a:
        anchor = 0
        cursor = len(value)

    elif ctrl and event.key == pg.K_c:
        clipboard_copy(value[start:end])

    elif ctrl and event.key == pg.K_x:
        clipboard_copy(value[start:end])
        insert_text("")

    elif ctrl and event.key == pg.K_v:
        insert_text(clipboard_paste())

    elif event.key == pg.K_BACKSPACE:
        if start != end:
            insert_text("")
        elif cursor > 0:
            value = value[:cursor - 1] + value[cursor:]
            cursor -= 1
            anchor = cursor

    elif event.key == pg.K_DELETE:
        if start != end:
            insert_text("")
        elif cursor < len(value):
            value = value[:cursor] + value[cursor + 1:]

    elif event.key == pg.K_LEFT:
        cursor = start if start != end and not shift else max(0, cursor - 1)
        if not shift:
            anchor = cursor

    elif event.key == pg.K_RIGHT:
        cursor = end if start != end and not shift else min(len(value), cursor + 1)
        if not shift:
            anchor = cursor

    elif event.key == pg.K_HOME:
        cursor = 0
        if not shift:
            anchor = cursor

    elif event.key == pg.K_END:
        cursor = len(value)
        if not shift:
            anchor = cursor

    elif event.key in (pg.K_RETURN, pg.K_KP_ENTER):
        deck["focus"] = None

    elif not ctrl and event.unicode.isprintable():
        insert_text(event.unicode)

    # Store updated text and selection
    if deck["focus"] is not None:
        deck_field(deck, value)

    deck["cursor"] = cursor
    deck["anchor"] = anchor


# Draw a selectable text box -------------------------------------------------------------
def draw_deck_input(screen, rect, value, font, focused, cursor=0, anchor=0):
    pg.draw.rect(screen, "white", rect)
    pg.draw.rect(screen, "black" if focused else (150, 150, 150), rect, 2)

    # Keep text and selection inside the box
    old_clip = screen.get_clip()
    screen.set_clip(old_clip.clip(rect.inflate(-5, -4)))

    offset = deck_text_offset(rect, value, font, cursor if focused else len(value))
    text_x = rect.left + 7 + offset
    text_y = rect.centery - font.get_height() // 2

    # Highlight selected text
    if focused and cursor != anchor:
        start, end = sorted((cursor, anchor))
        select_x = text_x + font.size(value[:start])[0]
        select_width = font.size(value[start:end])[0]
        pg.draw.rect(screen, (90, 145, 235), pg.Rect(select_x, text_y, select_width, font.get_height()))

    surface = font.render(value, True, "black")
    screen.blit(surface, (text_x, text_y))

    # Display cursor when typing
    if focused and pg.time.get_ticks() // 450 % 2 == 0:
        cursor_x = text_x + font.size(value[:cursor])[0]
        pg.draw.line(screen, "black", (cursor_x, text_y), (cursor_x, text_y + font.get_height()), 1)

    screen.set_clip(old_clip)












# Deck management screen ______________________________________________________________________________________________________________________________________________
def deck_list_screen(screen, scale, events, manager):
    cur_width, cur_height = screen.get_size()
    decks = manager["decks"]

    font = pg.font.SysFont("Arial", max(12, int(22 * scale)))
    title_font = pg.font.SysFont("Arial", max(18, int(34 * scale)))

    # Fixed buttons and scrollable list --------------------------------------------------
    new_rect = pg.Rect(int(30 * scale), int(85 * scale), int(175 * scale), int(45 * scale))
    back_rect = pg.Rect(cur_width - int(205 * scale), int(85 * scale), int(175 * scale), int(45 * scale))
    area = pg.Rect(int(30 * scale), int(155 * scale), max(1, cur_width - int(60 * scale)), max(1, cur_height - int(195 * scale)))
    row_step = max(25, int(70 * scale))

    max_scroll = max(0, len(decks) * row_step - area.height)
    manager["scroll"] = max(0, min(manager["scroll"], max_scroll))

    # Get the controls for a particular deck
    def deck_row(i):
        row = pg.Rect(area.left + int(10 * scale), area.top + i * row_step - manager["scroll"], area.width - int(20 * scale), int(55 * scale))
        edit_rect = pg.Rect(row.right - int(165 * scale), row.top + int(8 * scale), int(75 * scale), int(38 * scale))
        delete_rect = pg.Rect(row.right - int(82 * scale), row.top + int(8 * scale), int(75 * scale), int(38 * scale))
        return row, edit_rect, delete_rect

    # Delete confirmation popup
    popup = pg.Rect(0, 0, int(400 * scale), int(160 * scale))
    popup.center = (cur_width // 2, cur_height // 2)

    yes_rect = pg.Rect(popup.left + int(35 * scale), popup.bottom - int(62 * scale), int(145 * scale), int(42 * scale))
    no_rect = pg.Rect(popup.right - int(180 * scale), yes_rect.top, yes_rect.width, yes_rect.height)

    # Events -----------------------------------------------------------------------------
    for event in events:
        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            if manager["confirm"] is not None:
                manager["confirm"] = None
            else:
                return "game_select", None

        elif event.type == pg.MOUSEWHEEL and manager["confirm"] is None:
            if area.collidepoint(pg.mouse.get_pos()):
                manager["scroll"] = max(0, min(max_scroll, manager["scroll"] - event.y * row_step))

        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            mouse = event.pos

            # Confirm or cancel deck deletion
            if manager["confirm"] is not None:
                if yes_rect.collidepoint(mouse):
                    index = manager["confirm"]
                    del decks[index]
                    save_decks(decks)
                    manager["scroll"] = 0
                    manager["confirm"] = None

                elif no_rect.collidepoint(mouse):
                    manager["confirm"] = None

                continue

            # Create a new deck
            if new_rect.collidepoint(mouse):
                return "deck", load_deck()

            # Return to game selection
            if back_rect.collidepoint(mouse):
                return "game_select", None

            # Edit or delete an existing deck
            if area.collidepoint(mouse):
                for i, deck in enumerate(decks):
                    row, edit_rect, delete_rect = deck_row(i)

                    if edit_rect.collidepoint(mouse):
                        return "deck", load_deck(deck)

                    elif delete_rect.collidepoint(mouse):
                        manager["confirm"] = i
                        break

    # Title -----------------------------------------------------------------
    title = title_font.render("Your Decks", True, "black")
    screen.blit(title, title.get_rect(midtop=(cur_width // 2, int(25 * scale))))

    draw_simple_button(screen, new_rect, "New Deck", scale, (40, 115, 235))
    draw_simple_button(screen, back_rect, "Back", scale)

    # Draw scrollable deck list ----------------------------------------------------------
    pg.draw.rect(screen, (246, 246, 246), area)
    pg.draw.rect(screen, (190, 190, 190), area, 1)

    old_clip = screen.get_clip()
    screen.set_clip(area)

    if not decks:
        text = font.render("No decks saved. Click New Deck.", True, "black")
        screen.blit(text, (area.left + int(15 * scale), area.top + int(20 * scale)))

    for i, deck in enumerate(decks):
        row, edit_rect, delete_rect = deck_row(i)

        if not row.colliderect(area):
            continue

        pg.draw.rect(screen, "white", row)
        pg.draw.rect(screen, (190, 190, 190), row, 1)

        deck_name = deck.get("deck_name", "") or "Untitled Deck"
        text = font.render(deck_name, True, "black")

        # Clip long deck names before the action buttons
        name_clip = pg.Rect(row.left + int(10 * scale), row.top, max(1, edit_rect.left - row.left - int(20 * scale)), row.height)
        screen.set_clip(old_clip.clip(area).clip(name_clip))
        screen.blit(text, (name_clip.left, row.centery - text.get_height() // 2))
        screen.set_clip(area)

        draw_simple_button(screen, edit_rect, "Edit", scale)
        draw_simple_button(screen, delete_rect, "Delete", scale, (175, 55, 55))

    screen.set_clip(old_clip)

    # Delete confirmation popup ---------------------------------------------------------
    if manager["confirm"] is not None:
        overlay = pg.Surface((cur_width, cur_height), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 110))
        screen.blit(overlay, (0, 0))

        pg.draw.rect(screen, "white", popup)
        pg.draw.rect(screen, "black", popup, 2)

        confirm_text = font.render("Are you sure you want to delete this deck?", True, "black")

        # Shrink text to fit the popup
        confirm_size = max(10, int(22 * scale))
        while confirm_text.get_width() > popup.width - 15 and confirm_size > 9:
            confirm_size -= 1
            confirm_text = pg.font.SysFont("Arial", confirm_size).render("Are you sure you want to delete this deck?", True, "black")

        screen.blit(confirm_text, confirm_text.get_rect(center=(popup.centerx, popup.top + int(45 * scale))))

        draw_simple_button(screen, yes_rect, "Delete", scale, (175, 55, 55))
        draw_simple_button(screen, no_rect, "Cancel", scale)

    return "deck_list", None












# Deck screen ______________________________________________________________________________________________________________________________________________
def deck_screen(screen, scale, events, deck, decks):
    cur_width, cur_height = screen.get_size()

    # Fonts ----------------------------------------------------------------
    font = pg.font.SysFont("Arial", max(12, int(20 * scale)))
    small_font = pg.font.SysFont("Arial", max(11, int(17 * scale)))
    title_font = pg.font.SysFont("Arial", max(16, int(34 * scale)))

    # Fixed layout ---------------------------------------------------------
    margin = max(5, int(25 * scale))
    row_height = max(15, int(36 * scale))
    row_step = max(20, int(55 * scale))

    # Area containing the scrolling word list
    area = pg.Rect(margin, int(170 * scale), max(1, cur_width - int(215 * scale)), max(1, cur_height - int(225 * scale)))

    # Deck name text box
    name_rect = pg.Rect(area.left + int(130 * scale), int(106 * scale), int(260 * scale), row_height)

    # Save and Cancel buttons stay fixed when scrolling
    save_rect = pg.Rect(cur_width - int(165 * scale), int(210 * scale), int(135 * scale), int(46 * scale))
    cancel_rect = pg.Rect(save_rect.x, save_rect.bottom + int(16 * scale), save_rect.width, save_rect.height)

    # Get the position of a word's text box
    def word_rect(i):
        return pg.Rect(area.left + int(85 * scale), area.top + int(15 * scale) + i * row_step - deck["scroll"], int(230 * scale), row_height)

    # Get the position of a word's group dropdown
    def group_rect(i):
        wr = word_rect(i)
        return pg.Rect(wr.right + int(10 * scale), wr.top, int(147 * scale), row_height)

    # Get the positions of the add words controls
    def add_controls():
        y = area.top + int(15 * scale) + len(deck["words"]) * row_step - deck["scroll"]
        count_rect = pg.Rect(area.left + int(85 * scale), y, int(65 * scale), row_height)
        add_rect = pg.Rect(count_rect.right + int(12 * scale), y, int(150 * scale), row_height)
        return count_rect, add_rect

    # Calculate maximum scrolling distance
    def max_scroll():
        total_height = int(30 * scale) + (len(deck["words"]) + 1) * row_step
        return max(0, total_height - area.height)

    # Calculate the group dropdown position
    def popup_info():
        if deck["dropdown"] is None:
            return None

        group_button = group_rect(deck["dropdown"])
        options = ["+ New group"] + deck["groups"]

        visible = min(5, len(options))
        item_height = max(18, int(32 * scale))
        popup_y = group_button.bottom

        # Keep dropdown inside the scrolling area
        if popup_y + visible * item_height > area.bottom:
            popup_y = group_button.top - visible * item_height

        popup_y = max(area.top, min(popup_y, area.bottom - visible * item_height))
        return pg.Rect(group_button.x, popup_y, group_button.width, visible * item_height), options, item_height, visible

    # Get rectangle of the currently selected text field
    def focused_rect():
        focus = deck["focus"]

        if focus == "deck_name":
            return name_rect
        elif focus == "count":
            return add_controls()[0]
        elif isinstance(focus, tuple):
            return word_rect(focus[1])

        return None

    # Select a field and position its text cursor
    def select_field(focus, rect, mouse_x):
        deck["focus"] = focus
        value = deck_field(deck)
        deck["cursor"] = deck_cursor_at(rect, value, font, mouse_x, len(value))
        deck["anchor"] = deck["cursor"]
        deck["select_drag"] = True

    deck["scroll"] = max(0, min(deck["scroll"], max_scroll()))

    # Events ----------------------------------------------------------------
    for event in events:

        # Keyboard input and text editing
        if event.type == pg.KEYDOWN:

            # Return to deck list when ESC is pressed
            if event.key == pg.K_ESCAPE:
                return "deck_list"

            # Select, copy, paste, delete or type text
            deck_key_input(deck, event)

        # Mouse wheel scrolling
        elif event.type == pg.MOUSEWHEEL:
            mouse = pg.mouse.get_pos()
            info = popup_info()

            # Scroll through groups if the dropdown is open
            if info and info[0].collidepoint(mouse):
                visible = info[3]
                deck["group_scroll"] = max(0, min(len(info[1]) - visible, deck["group_scroll"] - event.y))

            # Otherwise scroll through the word list
            elif area.collidepoint(mouse):
                deck["scroll"] = max(0, min(max_scroll(), deck["scroll"] - event.y * row_step))
                deck["dropdown"] = None

        # Select text while dragging the mouse
        elif event.type == pg.MOUSEMOTION:
            if deck["select_drag"] and deck["focus"] is not None and event.buttons[0]:
                rect = focused_rect()

                if rect is not None:
                    value = deck_field(deck)
                    deck["cursor"] = deck_cursor_at(rect, value, font, event.pos[0], deck["cursor"])

        # Stop selecting text on mouse release
        elif event.type == pg.MOUSEBUTTONUP and event.button == 1:
            deck["select_drag"] = False

        # Mouse clicks
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            mouse = event.pos

            # Cancel without saving
            if cancel_rect.collidepoint(mouse):
                return "deck_list"

            # Save deck data
            if save_rect.collidepoint(mouse):
                name = deck["deck_name"].strip()
                original_name = deck["original_name"]

                if not name:
                    deck["error"] = "Enter a deck name before saving."
                    continue

                # Deny duplicate names, ignoring capitalization
                duplicate = any(existing["deck_name"].strip().casefold() == name.casefold() and (original_name is None or existing["deck_name"].strip().casefold() != original_name.strip().casefold()) for existing in decks)

                if duplicate:
                    deck["error"] = "A deck with this name already exists."
                    continue

                # Prepare data for saving
                data = {"deck_name": name, "groups": deck["groups"], "words": [{"word": word["word"].strip(), "group": word["group"]} for word in deck["words"] if word["word"].strip()]}

                # Update existing deck or add a new deck
                if original_name is not None:
                    for i, existing in enumerate(decks):
                        if existing["deck_name"].strip().casefold() == original_name.strip().casefold():
                            decks[i] = data
                            break
                    else:
                        decks.append(data)
                else:
                    decks.append(data)

                # Create file or overwrite existing data
                save_decks(decks)
                return "deck_list"

            # Choose an existing group or create a new group
            info = popup_info()

            if info and info[0].collidepoint(mouse):
                popup, options, item_height, visible = info
                option_index = deck["group_scroll"] + (mouse[1] - popup.top) // item_height

                if option_index < len(options):

                    # Create a new numbered group
                    if option_index == 0:
                        new_group = f"Group {len(deck['groups']) + 1}"
                        deck["groups"].append(new_group)
                        deck["words"][deck["dropdown"]]["group"] = new_group

                    # Assign an existing group
                    else:
                        deck["words"][deck["dropdown"]]["group"] = options[option_index]

                deck["dropdown"] = None
                continue

            deck["dropdown"] = None
            deck["focus"] = None
            deck["select_drag"] = False

            # Select deck name text box
            if name_rect.collidepoint(mouse):
                select_field("deck_name", name_rect, mouse[0])

            # Select a field in the scrolling area
            elif area.collidepoint(mouse):

                # Word fields and group dropdowns
                for i in range(len(deck["words"])):
                    wr = word_rect(i)
                    gr = group_rect(i)

                    if wr.collidepoint(mouse):
                        select_field(("word", i), wr, mouse[0])
                        break

                    if gr.collidepoint(mouse):
                        deck["dropdown"] = i
                        deck["group_scroll"] = 0
                        break

                else:
                    # Add the requested number of new word boxes
                    count_rect, add_rect = add_controls()

                    if count_rect.collidepoint(mouse):
                        select_field("count", count_rect, mouse[0])

                    elif add_rect.collidepoint(mouse) and deck["count"].isdigit():
                        number = min(200, int(deck["count"]))

                        if number > 0:
                            deck["words"].extend({"word": "", "group": deck["groups"][0]} for _ in range(number))
                            deck["scroll"] = max_scroll()

    deck["scroll"] = max(0, min(deck["scroll"], max_scroll()))

    # Title and deck name --------------------------------------------------
    title = title_font.render("Deck Editor", True, "black")
    screen.blit(title, title.get_rect(midtop=(cur_width // 2, int(30 * scale))))

    name_label = font.render("Deck name:", True, "black")
    screen.blit(name_label, (area.left, name_rect.centery - name_label.get_height() // 2))
    draw_deck_input(screen, name_rect, deck["deck_name"], font, deck["focus"] == "deck_name", deck["cursor"] if deck["focus"] == "deck_name" else 0, deck["anchor"] if deck["focus"] == "deck_name" else 0)

    # Show saving errors
    if deck["error"]:
        error_font = pg.font.SysFont("Arial", max(10, int(16 * scale)))
        error_text = error_font.render(deck["error"], True, (190, 40, 40))
        screen.blit(error_text, (area.left, int(145 * scale)))

    # Scrollable word list --------------------------------------------------
    pg.draw.rect(screen, (246, 246, 246), area)
    pg.draw.rect(screen, (190, 190, 190), area, 1)

    # Clip drawing to the scrollable area
    old_clip = screen.get_clip()
    screen.set_clip(area)

    # Draw word boxes and group dropdowns
    for i, word in enumerate(deck["words"]):
        wr = word_rect(i)

        if not wr.colliderect(area):
            continue

        gr = group_rect(i)

        # Word number
        word_label = small_font.render(f"Word {i + 1}", True, "black")
        screen.blit(word_label, (area.left + int(7 * scale), wr.centery - word_label.get_height() // 2))

        # Word text box
        focused = deck["focus"] == ("word", i)
        draw_deck_input(screen, wr, word["word"], font, focused, deck["cursor"] if focused else 0, deck["anchor"] if focused else 0)

        # Group dropdown
        pg.draw.rect(screen, "white", gr)
        pg.draw.rect(screen, (110, 110, 110), gr, 1)

        group_text = small_font.render(word["group"] + " v", True, "black")
        screen.blit(group_text, (gr.left + int(6 * scale), gr.centery - group_text.get_height() // 2))

    # Add more words below the list
    count_rect, add_rect = add_controls()

    if count_rect.colliderect(area):
        add_label = small_font.render("Add:", True, "black")
        screen.blit(add_label, (area.left + int(7 * scale), count_rect.centery - add_label.get_height() // 2))

        focused = deck["focus"] == "count"
        draw_deck_input(screen, count_rect, deck["count"], font, focused, deck["cursor"] if focused else 0, deck["anchor"] if focused else 0)

        # Add words button
        pg.draw.rect(screen, (55, 55, 55), add_rect)
        add_text = small_font.render("Add words", True, "white")
        screen.blit(add_text, add_text.get_rect(center=add_rect.center))

    # Draw dropdown last so it appears over other word boxes
    info = popup_info()

    if info:
        popup, options, item_height, visible = info

        for n in range(visible):
            idx = deck["group_scroll"] + n

            if idx >= len(options):
                break

            option_rect = pg.Rect(popup.x, popup.y + n * item_height, popup.width, item_height)

            pg.draw.rect(screen, "white", option_rect)
            pg.draw.rect(screen, (130, 130, 130), option_rect, 1)

            option_text = small_font.render(options[idx], True, "black")
            screen.blit(option_text, (option_rect.left + int(7 * scale), option_rect.centery - option_text.get_height() // 2))

    # Restore normal drawing area
    screen.set_clip(old_clip)

    # Scrollbar -------------------------------------------------------------
    scroll_max = max_scroll()

    if scroll_max:
        track = pg.Rect(area.right - max(4, int(7 * scale)), area.top, max(4, int(7 * scale)), area.height)
        thumb_height = max(20, int(area.height * area.height / (area.height + scroll_max)))
        thumb_top = area.top + int((area.height - thumb_height) * deck["scroll"] / scroll_max)

        pg.draw.rect(screen, (195, 195, 195), track)
        pg.draw.rect(screen, (95, 95, 95), pg.Rect(track.x, thumb_top, track.width, thumb_height))

    # Fixed Save and Cancel buttons ----------------------------------------
    pg.draw.rect(screen, (40, 115, 235), save_rect)     # Save button
    pg.draw.rect(screen, (55, 55, 55), cancel_rect)     # Cancel button

    # Draw button text
    for label, rect in (("Save", save_rect), ("Cancel", cancel_rect)):
        label_text = font.render(label, True, "white")
        screen.blit(label_text, label_text.get_rect(center=rect.center))

    return "deck"












# Game Screens ______________________________________________________________________________________________________________________________________________
# Catch the falling words -------------------------------------------------


# Find words that can be used in the Catch game -------------------------------------------
def catch_sources(deck):
    words = [{"word": item["word"].strip(), "group": item["group"]} for item in deck["words"] if item.get("word", "").strip()]
    sources = []

    # Remove repeated words
    def unique(values):
        result = []
        seen = set()

        for value in values:
            if value.casefold() not in seen:
                result.append(value)
                seen.add(value.casefold())

        return result

    # Find a main word with at least one associated and one unrelated word
    for item in words:
        matches = unique([w["word"] for w in words if w["group"] == item["group"] and w["word"].casefold() != item["word"].casefold()])
        group_names = {w["word"].casefold() for w in words if w["group"] == item["group"]}
        others = unique([w["word"] for w in words if w["group"] != item["group"] and w["word"].casefold() not in group_names])

        if matches and others:
            sources.append({"word": item["word"], "group": item["group"], "matches": matches, "others": others})

    return sources


# Create Catch game state ----------------------------------------------------------------
def new_catch_state():
    return {
        "decks": load_decks(),
        "deck_index": 0,
        "mode": "Timed",
        "seconds": "60",
        "seconds_focus": False,
        "seconds_selected": False,
        "start_speed": 160,
        "speed_up": True,
        "speed_gain": 20,
        "phase": "setup",
        "error": "",
        "drops": [],
        "results": [],
        "correct_caught": 0,
        "wrong_caught": 0,
        "correct_missed": 0,
        "wrong_missed": 0,
        "results_scroll": 0,
        "feedback": "",
        "feedback_color": "black",
        "feedback_until": 0,
        "basket_x": None,
        "elapsed_final": 0
    }


# Set up a new Catch game ----------------------------------------------------------------
def catch_start(state, width):
    deck = state["decks"][state["deck_index"]]
    sources = catch_sources(deck)

    # Choose a random main word for the basket
    state["source"] = random.choice(sources)

    state["phase"] = "playing"
    state["drops"] = []
    state["results"] = []
    state["correct_caught"] = 0
    state["wrong_caught"] = 0
    state["correct_missed"] = 0
    state["wrong_missed"] = 0
    state["basket_x"] = width // 2
    state["start_ticks"] = pg.time.get_ticks()
    state["last_spawn"] = state["start_ticks"]
    state["elapsed_final"] = 0
    state["feedback"] = ""


# Finish the game and stop the timer ------------------------------------------------------
def catch_finish(state, elapsed):
    state["phase"] = "results"
    state["elapsed_final"] = elapsed
    state["results_scroll"] = 0


# Record a collected or missed word -------------------------------------------------------
def catch_record(state, drop, result, elapsed):
    word_time = elapsed - drop["spawn_time"]

    state["results"].append({"word": drop["word"], "result": result, "time": max(0, word_time)})

    if result == "Correct catch":
        state["correct_caught"] += 1
        state["feedback"] = "Correct"
        state["feedback_color"] = (25, 135, 55)

    elif result == "Wrong catch":
        state["wrong_caught"] += 1
        state["feedback"] = "Incorrect"
        state["feedback_color"] = (185, 40, 40)

    elif result == "Missed correct":
        state["correct_missed"] += 1
        state["feedback"] = "Correct word missed"
        state["feedback_color"] = (185, 40, 40)

    else:
        state["wrong_missed"] += 1

    if result != "Missed wrong":
        state["feedback_until"] = pg.time.get_ticks() + 650


# Catch game setup screen ----------------------------------------------------------------
def catch_setup(screen, scale, events, state):
    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(21 * scale)))
    title_font = pg.font.SysFont("Arial", max(18, int(35 * scale)))

    center_x = cur_width // 2

    # Configuration rows
    rows = {
        "deck": int(145 * scale),
        "mode": int(200 * scale),
        "seconds": int(255 * scale),
        "speed": int(310 * scale),
        "speed_up": int(365 * scale),
        "gain": int(420 * scale)
    }

    # Left and right controls
    def control_rects(y):
        left = pg.Rect(center_x - int(45 * scale), y - int(18 * scale), int(40 * scale), int(38 * scale))
        right = pg.Rect(center_x + int(220 * scale), y - int(18 * scale), int(40 * scale), int(38 * scale))
        return left, right

    # Seconds text box
    seconds_left, seconds_right = control_rects(rows["seconds"])
    seconds_rect = pg.Rect(seconds_left.right + int(22 * scale), rows["seconds"] - int(18 * scale), int(135 * scale), int(38 * scale))

    # Fixed buttons
    back_rect = pg.Rect(int(25 * scale), int(25 * scale), int(105 * scale), int(40 * scale))
    start_rect = pg.Rect(0, 0, int(190 * scale), int(48 * scale))
    start_rect.center = (center_x, cur_height - int(60 * scale))

    decks = state["decks"]

    # Events -----------------------------------------------------------------------------
    for event in events:

        if event.type == pg.KEYDOWN:

            # Return to game selection
            if event.key == pg.K_ESCAPE:
                return "game_select"

            # Type the duration in seconds
            if state["seconds_focus"]:
                ctrl = bool(event.mod & pg.KMOD_CTRL)

                if ctrl and event.key == pg.K_a:
                    state["seconds_selected"] = True

                elif ctrl and event.key == pg.K_v:
                    pasted = "".join(char for char in clipboard_paste() if char.isdigit())
                    if pasted:
                        state["seconds"] = pasted[:5] if state["seconds_selected"] else (state["seconds"] + pasted)[:5]
                        state["seconds_selected"] = False

                elif event.key == pg.K_BACKSPACE:
                    if state["seconds_selected"]:
                        state["seconds"] = ""
                    else:
                        state["seconds"] = state["seconds"][:-1]
                    state["seconds_selected"] = False

                elif event.key in (pg.K_RETURN, pg.K_KP_ENTER):
                    state["seconds_focus"] = False
                    state["seconds_selected"] = False

                elif event.unicode.isdigit():
                    if state["seconds_selected"]:
                        state["seconds"] = ""

                    state["seconds"] = (state["seconds"] + event.unicode)[:5]
                    state["seconds_selected"] = False

        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            mouse = event.pos

            # Back button
            if back_rect.collidepoint(mouse):
                return "game_select"

            # Start game
            if start_rect.collidepoint(mouse):

                if not decks:
                    state["error"] = "Create and save a deck first."

                elif not catch_sources(decks[state["deck_index"]]):
                    state["error"] = "Deck needs 2 related words and 1 unrelated word."

                elif state["mode"] == "Timed" and (not state["seconds"].isdigit() or int(state["seconds"]) < 1):
                    state["error"] = "Enter a valid number of seconds."

                else:
                    state["error"] = ""
                    state["seconds_focus"] = False
                    catch_start(state, cur_width)

                continue

            # Select seconds text box
            state["seconds_focus"] = state["mode"] == "Timed" and seconds_rect.collidepoint(mouse)
            state["seconds_selected"] = state["seconds_focus"]

            if state["seconds_focus"]:
                continue

            # Change settings using arrows
            for setting, y in rows.items():
                if setting == "seconds":
                    continue

                if setting == "gain" and not state["speed_up"]:
                    continue

                left, right = control_rects(y)
                direction = -1 if left.collidepoint(mouse) else 1 if right.collidepoint(mouse) else 0

                if direction == 0:
                    continue

                if setting == "deck" and decks:
                    state["deck_index"] = (state["deck_index"] + direction) % len(decks)

                elif setting == "mode":
                    state["mode"] = "Infinite" if state["mode"] == "Timed" else "Timed"

                elif setting == "speed":
                    state["start_speed"] = max(60, min(600, state["start_speed"] + direction * 20))

                elif setting == "speed_up":
                    state["speed_up"] = not state["speed_up"]

                elif setting == "gain":
                    state["speed_gain"] = max(0, min(200, state["speed_gain"] + direction * 10))

                state["error"] = ""
                break

    # Title and buttons -----------------------------------------------------------------
    title = title_font.render("Catch Game Setup", True, "black")
    screen.blit(title, title.get_rect(midtop=(center_x, int(45 * scale))))

    draw_simple_button(screen, back_rect, "Back", scale)
    draw_simple_button(screen, start_rect, "Start", scale, (40, 115, 235))

    # Labels and values ------------------------------------------------------------------
    labels = {"deck": "Deck", "mode": "Mode", "seconds": "Seconds", "speed": "Initial speed", "speed_up": "Speed up", "gain": "Increase / 10 s"}

    values = {
        "deck": decks[state["deck_index"]]["deck_name"] if decks else "No decks",
        "mode": state["mode"],
        "seconds": state["seconds"],
        "speed": f"{state['start_speed']} px/s",
        "speed_up": "Yes" if state["speed_up"] else "No",
        "gain": f"+{state['speed_gain']} px/s"
    }

    for setting, y in rows.items():

        if setting == "seconds" and state["mode"] == "Infinite":
            continue

        if setting == "gain" and not state["speed_up"]:
            continue

        label = font.render(labels[setting], True, "black")
        screen.blit(label, (center_x - int(270 * scale), y - label.get_height() // 2))

        if setting == "seconds":
            focused = state["seconds_focus"]
            length = len(state["seconds"])
            anchor = 0 if state["seconds_selected"] else length
            draw_deck_input(screen, seconds_rect, state["seconds"], font, focused, length, anchor)
            continue

        left, right = control_rects(y)

        draw_simple_button(screen, left, "<", scale)
        draw_simple_button(screen, right, ">", scale)

        # Draw the selected value between arrows
        text_area = pg.Rect(left.right, y - int(20 * scale), right.left - left.right, int(40 * scale))
        value_size = max(10, int(20 * scale))
        value_font = pg.font.SysFont("Arial", value_size)

        while value_font.size(values[setting])[0] > text_area.width - 8 and value_size > 9:
            value_size -= 1
            value_font = pg.font.SysFont("Arial", value_size)

        value_text = value_font.render(values[setting], True, "black")
        old_clip = screen.get_clip()
        screen.set_clip(old_clip.clip(text_area))
        screen.blit(value_text, value_text.get_rect(center=text_area.center))
        screen.set_clip(old_clip)

    # Explanations and error messages ----------------------------------------------------
    hint_font = pg.font.SysFont("Arial", max(10, int(15 * scale)))
    hint = hint_font.render("Both modes stop after 3 wrong catches or 3 correct misses.", True, (75, 75, 75))
    screen.blit(hint, hint.get_rect(center=(center_x, int(475 * scale))))

    if state["error"]:
        error = hint_font.render(state["error"], True, (190, 40, 40))
        screen.blit(error, error.get_rect(center=(center_x, start_rect.top - int(15 * scale))))

    return "catch_words"


# Catch game results screen --------------------------------------------------------------
def catch_results(screen, scale, events, state):
    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(18 * scale)))
    title_font = pg.font.SysFont("Arial", max(18, int(34 * scale)))
    small_font = pg.font.SysFont("Arial", max(11, int(17 * scale)))

    results = state["results"]
    catches = [result for result in results if result["result"] in ("Correct catch", "Wrong catch")]
    average_time = sum(result["time"] for result in catches) / len(catches) if catches else 0

    # Results table
    area = pg.Rect(int(65 * scale), int(145 * scale), max(1, cur_width - int(130 * scale)), max(1, cur_height - int(375 * scale)))
    row_height = max(20, int(35 * scale))
    max_scroll = max(0, len(results) * row_height - area.height)

    state["results_scroll"] = max(0, min(state["results_scroll"], max_scroll))

    back_rect = pg.Rect(0, 0, int(185 * scale), int(43 * scale))
    back_rect.center = (cur_width // 2, cur_height - int(38 * scale))

    # Events -----------------------------------------------------------------------------
    for event in events:

        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            return "game_select"

        elif event.type == pg.MOUSEWHEEL:
            if area.collidepoint(pg.mouse.get_pos()):
                state["results_scroll"] = max(0, min(max_scroll, state["results_scroll"] - event.y * row_height))

        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if back_rect.collidepoint(event.pos):
                return "game_select"

    # Title ------------------------------------------------------------------------------
    title = title_font.render("Catch Game Results", True, "black")
    screen.blit(title, title.get_rect(midtop=(cur_width // 2, int(25 * scale))))

    # Table headings
    columns = [area.left + int(12 * scale), area.left + int(75 * scale), area.left + int(290 * scale), area.left + int(395 * scale)]

    for x, heading in zip(columns, ("No.", "Word", "Time", "Result")):
        text = font.render(heading, True, "black")
        screen.blit(text, (x, area.top - int(27 * scale)))

    # Scrollable results table -----------------------------------------------------------
    pg.draw.rect(screen, (248, 248, 248), area)
    pg.draw.rect(screen, (165, 165, 165), area, 1)

    old_clip = screen.get_clip()
    screen.set_clip(area)

    for i, result in enumerate(results):
        y = area.top + i * row_height - state["results_scroll"]

        if y + row_height < area.top or y > area.bottom:
            continue

        pg.draw.line(screen, (195, 195, 195), (area.left, y + row_height), (area.right, y + row_height))

        values = [str(i + 1), result["word"], f"{result['time']:.2f} s", result["result"]]

        for j, (x, value) in enumerate(zip(columns, values)):
            color = (25, 135, 55) if value == "Correct catch" else (185, 40, 40) if value in ("Wrong catch", "Missed correct") else "black"

            # Keep text inside its column
            column_right = columns[j + 1] if j + 1 < len(columns) else area.right
            cell = pg.Rect(x, y, max(1, column_right - x - int(5 * scale)), row_height)

            text = small_font.render(value, True, color)
            screen.set_clip(old_clip.clip(area).clip(cell))
            screen.blit(text, (x, y + (row_height - text.get_height()) // 2))
            screen.set_clip(area)

    screen.set_clip(old_clip)

    # Game statistics --------------------------------------------------------------------
    summaries = [
        f"Correct caught: {state['correct_caught']}",
        f"Wrong caught: {state['wrong_caught']}",
        f"Correct missed: {state['correct_missed']}",
        f"Wrong missed: {state['wrong_missed']}",
        f"Average catch time: {average_time:.2f} s",
        f"Total time: {state['elapsed_final']:.2f} s"
    ]

    summary_y = area.bottom + int(18 * scale)

    for i, value in enumerate(summaries):
        text = small_font.render(value, True, "black")
        screen.blit(text, text.get_rect(center=(cur_width // 2, summary_y + i * int(23 * scale))))

    draw_simple_button(screen, back_rect, "Game Select", scale)

    return "catch_words"


# Catch the falling words gameplay -------------------------------------------------------
def catch_words_screen(screen, scale, events, state, dt):

    # Setup and results are part of this screen
    if state["phase"] == "setup":
        return catch_setup(screen, scale, events, state)

    if state["phase"] == "results":
        return catch_results(screen, scale, events, state)

    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(19 * scale)))
    small_font = pg.font.SysFont("Arial", max(11, int(17 * scale)))

    now = pg.time.get_ticks()
    elapsed = (now - state["start_ticks"]) / 1000.0

    # Stop timed games when the duration expires
    if state["mode"] == "Timed" and elapsed >= int(state["seconds"]):
        catch_finish(state, int(state["seconds"]))
        return "catch_words"

    # Basket dimensions ------------------------------------------------------------------
    basket_width = max(70, int(185 * scale))
    basket_height = max(35, int(92 * scale))

    basket_rect = pg.Rect(0, 0, basket_width, basket_height)
    basket_rect.midbottom = (int(state["basket_x"]), cur_height - int(25 * scale))

    # Area in which falling words are collected
    catch_area = pg.Rect(basket_rect.left + int(12 * scale), basket_rect.top + int(8 * scale), basket_rect.width - int(24 * scale), max(10, basket_rect.height // 2))

    # Movement ---------------------------------------------------------------------------
    for event in events:
        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            return "game_select"

    # Move basket with the arrow keys or A and D
    keys = pg.key.get_pressed()
    movement = 0

    if keys[pg.K_LEFT] or keys[pg.K_a]:
        movement -= 1

    if keys[pg.K_RIGHT] or keys[pg.K_d]:
        movement += 1

    basket_speed = 390 * scale
    state["basket_x"] += movement * basket_speed * min(max(dt, 0), 0.05)
    state["basket_x"] = max(basket_width // 2, min(cur_width - basket_width // 2, state["basket_x"]))

    basket_rect.midbottom = (int(state["basket_x"]), cur_height - int(25 * scale))
    catch_area.centerx = basket_rect.centerx

    # Falling speed ----------------------------------------------------------------------
    # Speed increases by the configured amount every 10 seconds
    speed = state["start_speed"]

    if state["speed_up"]:
        speed += state["speed_gain"] * int(elapsed // 10)

    speed *= scale

    # Spawn a falling word approximately every 1.25 seconds ------------------------------
    if now - state["last_spawn"] >= 1250:

        source = state["source"]
        is_correct = random.choice((True, False))

        if is_correct:
            word = random.choice(source["matches"])
        else:
            word = random.choice(source["others"])

        word_width = max(60, int(150 * scale))
        word_height = max(20, int(42 * scale))

        # Keep the word inside the window horizontally
        minimum_x = word_width // 2
        maximum_x = max(minimum_x, cur_width - word_width // 2)

        state["drops"].append({
            "word": word,
            "correct": is_correct,
            "x": random.randint(minimum_x, maximum_x),
            "y": -word_height,
            "spawn_time": elapsed
        })

        state["last_spawn"] = now

    # Move words and check collisions ----------------------------------------------------
    remaining_drops = []

    for drop in state["drops"]:
        drop["y"] += speed * min(max(dt, 0), 0.05)

        word_rect = pg.Rect(0, 0, max(60, int(150 * scale)), max(20, int(42 * scale)))
        word_rect.center = (int(drop["x"]), int(drop["y"]))

        # Word collected in basket
        if word_rect.colliderect(catch_area):

            if drop["correct"]:
                catch_record(state, drop, "Correct catch", elapsed)
            else:
                catch_record(state, drop, "Wrong catch", elapsed)

        # Word falls off the bottom of the window
        elif word_rect.top > cur_height:

            if drop["correct"]:
                catch_record(state, drop, "Missed correct", elapsed)
            else:
                catch_record(state, drop, "Missed wrong", elapsed)

        else:
            remaining_drops.append(drop)

    state["drops"] = remaining_drops

    # End either mode after three mistakes of either type
    if state["wrong_caught"] >= 3 or state["correct_missed"] >= 3:
        catch_finish(state, elapsed)
        return "catch_words"

    # Draw target word at the top --------------------------------------------------------
    main_word = state["source"]["word"]

    title_size = max(11, int(21 * scale))
    title_font = pg.font.SysFont("Arial", title_size)
    title_text = f"Catch words associated with: {main_word}"

    while title_font.size(title_text)[0] > cur_width - 20 and title_size > 10:
        title_size -= 1
        title_font = pg.font.SysFont("Arial", title_size)

    title = title_font.render(title_text, True, "black")
    screen.blit(title, title.get_rect(midtop=(cur_width // 2, int(25 * scale))))

    # Timer in the same upper area as Slingshot -------------------------------------------
    if state["mode"] == "Timed":
        remaining_time = max(0, int(state["seconds"]) - elapsed)
        timer_text = f"Time left: {remaining_time:.1f} s"
    else:
        timer_text = f"Time: {elapsed:.1f} s"

    timer = font.render(timer_text, True, "black")
    screen.blit(timer, timer.get_rect(midtop=(cur_width // 2, int(70 * scale))))

    # Show the current counts
    count_text = f"Wrong caught: {state['wrong_caught']}/3     Correct missed: {state['correct_missed']}/3"
    counts = small_font.render(count_text, True, "black")
    screen.blit(counts, counts.get_rect(midtop=(cur_width // 2, int(105 * scale))))

    # Draw falling words -----------------------------------------------------------------
    for drop in state["drops"]:
        word_rect = pg.Rect(0, 0, max(60, int(150 * scale)), max(20, int(42 * scale)))
        word_rect.center = (int(drop["x"]), int(drop["y"]))

        draw_word_box(screen, word_rect, drop["word"], scale)

    # Draw the basket as a semicircle -----------------------------------------------------
    # Draw the lower half of an ellipse to make an open-top basket
    basket_points = []

    for i in range(31):
        angle = math.pi * i / 30
        x = basket_rect.centerx + basket_rect.width / 2 * math.cos(angle)
        y = basket_rect.top + basket_rect.height * math.sin(angle)
        basket_points.append((int(x), int(y)))

    pg.draw.lines(screen, "black", False, basket_points, max(3, int(6 * scale)))

    # Draw the target word inside the basket
    basket_word_rect = pg.Rect(0, 0, max(50, int(130 * scale)), max(20, int(31 * scale)))
    basket_word_rect.center = (basket_rect.centerx, basket_rect.top + int(43 * scale))
    draw_word_box(screen, basket_word_rect, main_word, scale)

    # Show correct/incorrect feedback briefly
    if state["feedback"] and now < state["feedback_until"]:
        feedback = font.render(state["feedback"], True, state["feedback_color"])
        screen.blit(feedback, feedback.get_rect(center=(cur_width // 2, cur_height - int(45 * scale))))

    return "catch_words"












# Slingshot game data ______________________________________________________________________________________________________________________________________________
def slingshot_sources(deck, option_count):

    words = [{"word": item["word"].strip(), "group": item["group"]} for item in deck["words"] if item.get("word", "").strip()]
    sources = []

    # Remove duplicate choices while preserving their labels
    def unique(values):
        result = []
        seen = set()

        for value in values:
            key = value.casefold()

            if key not in seen:
                result.append(value)
                seen.add(key)

        return result

    # A valid main word needs a different matching word in its own group
    # and enough distinct words from other groups
    for item in words:
        matches = unique([w["word"] for w in words if w["group"] == item["group"] and w["word"].casefold() != item["word"].casefold()])
        others = unique([w["word"] for w in words if w["group"] != item["group"] and w["word"].casefold() != item["word"].casefold() and w["word"].casefold() not in {m.casefold() for m in matches}])

        if matches and len(others) >= option_count - 1:
            sources.append({"word": item["word"], "group": item["group"], "matches": matches, "others": others})

    return sources


# Create Slingshot game state -------------------------------------------------------------
def new_slingshot_state():
    return {
        "decks": load_decks(),
        "deck_index": 0,
        "options": 4,
        "rounds": 5,
        "mode": "Random",
        "main_index": 0,
        "phase": "setup",
        "error": "",
        "results": [],
        "round_index": 0,
        "dragging": False,
        "moving": False,
        "position": None,
        "velocity": pg.Vector2(0, 0),
        "window_size": None,
        "results_scroll": 0
    }


# Prepare a new Slingshot round -----------------------------------------------------------
def slingshot_new_round(state):
    deck = state["decks"][state["deck_index"]]
    sources = slingshot_sources(deck, state["options"])

    # Choose main word
    if state["mode"] == "Random":
        source = random.choice(sources)
    else:
        source = sources[state["main_index"] % len(sources)]

    # One matching word and the remaining incorrect options
    correct_word = random.choice(source["matches"])
    wrong_words = random.sample(source["others"], state["options"] - 1)

    choices = [{"word": correct_word, "correct": True}]
    choices.extend({"word": word, "correct": False} for word in wrong_words)
    random.shuffle(choices)

    state["main_word"] = source["word"]
    state["main_group"] = source["group"]
    state["choices"] = choices
    state["phase"] = "playing"
    state["dragging"] = False
    state["moving"] = False
    state["position"] = None
    state["velocity"] = pg.Vector2(0, 0)
    state["window_size"] = None
    state["start_time"] = pg.time.get_ticks()
    state["hit_index"] = None
    state["correct"] = False


# Draw a dotted line ----------------------------------------------------------------------
def draw_dotted_line(screen, color, start, end, spacing=12, radius=2):
    start = pg.Vector2(start)
    end = pg.Vector2(end)
    delta = end - start
    length = delta.length()

    if length < 1:
        return

    direction = delta.normalize()

    for distance in range(0, int(length) + 1, max(2, spacing)):
        point = start + direction * distance
        pg.draw.circle(screen, color, (int(point.x), int(point.y)), max(1, radius))


# Slingshot configuration screen -----------------------------------------------------------
def slingshot_setup(screen, scale, events, state):
    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(22 * scale)))
    title_font = pg.font.SysFont("Arial", max(18, int(36 * scale)))

    # Configuration controls ------------------------------------------------
    center_x = cur_width // 2
    row_x = int(305 * scale)

    start_rect = pg.Rect(0, 0, int(190 * scale), int(50 * scale))
    start_rect.center = (center_x, cur_height - int(70 * scale))

    back_rect = pg.Rect(int(25 * scale), int(25 * scale), int(105 * scale), int(40 * scale))

    # Rows for choosing settings
    rows = {
        "deck": int(155 * scale),
        "options": int(220 * scale),
        "rounds": int(285 * scale),
        "mode": int(350 * scale),
        "main": int(415 * scale)
    }

    # Left and right arrows beside each value
    def control_rects(y):
        left = pg.Rect(row_x, y - int(18 * scale), int(40 * scale), int(38 * scale))
        right = pg.Rect(row_x + int(270 * scale), y - int(18 * scale), int(40 * scale), int(38 * scale))
        return left, right

    decks = state["decks"]
    deck = decks[state["deck_index"]] if decks else None
    sources = slingshot_sources(deck, state["options"]) if deck else []

    if sources:
        state["main_index"] %= len(sources)

    # Events -----------------------------------------------------------------------------
    for event in events:

        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            return "game_select"

        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            mouse = event.pos

            if back_rect.collidepoint(mouse):
                return "game_select"

            if start_rect.collidepoint(mouse):

                # Make sure a valid deck has been chosen
                if not decks:
                    state["error"] = "Create and save a deck first."

                elif not sources:
                    state["error"] = f"Need 2 words in a group and {state['options'] - 1} distinct words from other groups."

                else:
                    state["error"] = ""
                    state["results"] = []
                    state["round_index"] = 0
                    slingshot_new_round(state)

                continue

            # Change configuration values
            for setting, y in rows.items():
                if setting == "main" and state["mode"] == "Random":
                    continue

                left, right = control_rects(y)
                direction = -1 if left.collidepoint(mouse) else 1 if right.collidepoint(mouse) else 0

                if direction == 0:
                    continue

                if setting == "deck" and decks:
                    state["deck_index"] = (state["deck_index"] + direction) % len(decks)
                    state["main_index"] = 0

                elif setting == "options":
                    state["options"] = max(2, min(8, state["options"] + direction))
                    state["main_index"] = 0

                elif setting == "rounds":
                    state["rounds"] = max(1, min(50, state["rounds"] + direction))

                elif setting == "mode":
                    state["mode"] = "Choose" if state["mode"] == "Random" else "Random"

                elif setting == "main" and sources:
                    state["main_index"] = (state["main_index"] + direction) % len(sources)

                state["error"] = ""
                break

    # Recalculate available words after changing settings
    deck = decks[state["deck_index"]] if decks else None
    sources = slingshot_sources(deck, state["options"]) if deck else []

    if sources:
        state["main_index"] %= len(sources)

    # Title ------------------------------------------------------------------------------
    title = title_font.render("Slingshot Setup", True, "black")
    screen.blit(title, title.get_rect(midtop=(center_x, int(55 * scale))))

    # Configuration options --------------------------------------------------------------
    values = {
        "deck": deck["deck_name"] if deck else "No decks",
        "options": str(state["options"]),
        "rounds": str(state["rounds"]),
        "mode": state["mode"],
        "main": (sources[state["main_index"]]["word"] if sources else "No valid words")
    }

    labels = {"deck": "Deck", "options": "Word options", "rounds": "Rounds", "mode": "Main word", "main": "Choose word"}

    for setting, y in rows.items():
        if setting == "main" and state["mode"] == "Random":
            continue

        label = font.render(labels[setting], True, "black")
        screen.blit(label, (int(135 * scale), y - label.get_height() // 2))

        left, right = control_rects(y)

        draw_simple_button(screen, left, "<", scale)
        draw_simple_button(screen, right, ">", scale)

        # Display selected value between the arrows
        text_area = pg.Rect(left.right, y - int(20 * scale), right.left - left.right, int(40 * scale))
        value_size = max(10, int(20 * scale))
        value_font = pg.font.SysFont("Arial", value_size)

        while value_font.size(values[setting])[0] > text_area.width - 5 and value_size > 9:
            value_size -= 1
            value_font = pg.font.SysFont("Arial", value_size)

        value_text = value_font.render(values[setting], True, "black")
        old_clip = screen.get_clip()
        screen.set_clip(old_clip.clip(text_area))
        screen.blit(value_text, value_text.get_rect(center=text_area.center))
        screen.set_clip(old_clip)

    # Start and Back buttons -------------------------------------------------------------
    draw_simple_button(screen, start_rect, "Start", scale, (40, 115, 235))
    draw_simple_button(screen, back_rect, "Back", scale)

    # Error messages
    if state["error"]:
        error_size = max(10, int(16 * scale))
        error_font = pg.font.SysFont("Arial", error_size)
        error_text = error_font.render(state["error"], True, (190, 40, 40))

        while error_text.get_width() > cur_width - 20 and error_size > 9:
            error_size -= 1
            error_text = pg.font.SysFont("Arial", error_size).render(state["error"], True, (190, 40, 40))

        screen.blit(error_text, error_text.get_rect(center=(center_x, start_rect.top - int(20 * scale))))

    return "slingshot"


# Slingshot results screen ---------------------------------------------------------------
def slingshot_results(screen, scale, events, state):
    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(20 * scale)))
    title_font = pg.font.SysFont("Arial", max(18, int(36 * scale)))

    results = state["results"]
    total_correct = sum(result["correct"] for result in results)
    total_incorrect = len(results) - total_correct
    average_time = sum(result["time"] for result in results) / len(results) if results else 0

    # Results table area
    area = pg.Rect(int(75 * scale), int(140 * scale), cur_width - int(150 * scale), max(1, cur_height - int(335 * scale)))
    row_height = max(20, int(38 * scale))
    max_scroll = max(0, len(results) * row_height - area.height)

    state["results_scroll"] = max(0, min(state["results_scroll"], max_scroll))

    back_rect = pg.Rect(0, 0, int(190 * scale), int(45 * scale))
    back_rect.center = (cur_width // 2, cur_height - int(45 * scale))

    # Events -----------------------------------------------------------------------------
    for event in events:
        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            return "game_select"

        elif event.type == pg.MOUSEWHEEL:
            if area.collidepoint(pg.mouse.get_pos()):
                state["results_scroll"] = max(0, min(max_scroll, state["results_scroll"] - event.y * row_height))

        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if back_rect.collidepoint(event.pos):
                return "game_select"

    # Title and table headings -----------------------------------------------------------
    title = title_font.render("Slingshot Results", True, "black")
    screen.blit(title, title.get_rect(midtop=(cur_width // 2, int(30 * scale))))

    header_y = area.top - int(27 * scale)
    columns = [area.left + int(20 * scale), area.left + area.width // 3, area.left + area.width * 2 // 3]

    for x, name in zip(columns, ("Round", "Time", "Result")):
        text = font.render(name, True, "black")
        screen.blit(text, (x, header_y))

    # Draw individual round results -------------------------------------------------------
    pg.draw.rect(screen, (248, 248, 248), area)
    pg.draw.rect(screen, (165, 165, 165), area, 1)

    old_clip = screen.get_clip()
    screen.set_clip(area)

    for i, result in enumerate(results):
        y = area.top + i * row_height - state["results_scroll"]

        if y + row_height < area.top or y > area.bottom:
            continue

        pg.draw.line(screen, (195, 195, 195), (area.left, y + row_height), (area.right, y + row_height))

        values = [str(i + 1), f"{result['time']:.2f} s", "Correct" if result["correct"] else "Incorrect"]

        for x, value in zip(columns, values):
            color = (25, 135, 55) if value == "Correct" else (185, 40, 40) if value == "Incorrect" else "black"
            text = font.render(value, True, color)
            screen.blit(text, (x, y + (row_height - text.get_height()) // 2))

    screen.set_clip(old_clip)

    # Summary ---------------------------------------------------------------------------
    summary_y = area.bottom + int(25 * scale)

    summaries = [
        f"Total correct: {total_correct}",
        f"Total incorrect: {total_incorrect}",
        f"Average time: {average_time:.2f} s"
    ]

    summary_font = pg.font.SysFont("Arial", max(10, int(19 * scale)))

    for i, value in enumerate(summaries):
        text = summary_font.render(value, True, "black")
        screen.blit(text, text.get_rect(center=(cur_width // 2, summary_y + i * int(25 * scale))))

    draw_simple_button(screen, back_rect, "Game Select", scale)

    return "slingshot"


# Slingshot game screen -------------------------------------------------------------------S
def slingshot_screen(screen, scale, events, state, dt):

    # Configuration and results are part of this game screen
    if state["phase"] == "setup":
        return slingshot_setup(screen, scale, events, state)

    if state["phase"] == "results":
        return slingshot_results(screen, scale, events, state)

    cur_width, cur_height = screen.get_size()

    font = pg.font.SysFont("Arial", max(12, int(19 * scale)))

    # Game layout ------------------------------------------------------------------------
    anchor = pg.Vector2(int(cur_width * 0.29), cur_height // 2)

    word_width = max(60, int(165 * scale))
    word_height = max(22, int(52 * scale))

    target_width = max(65, int(195 * scale))
    target_height = max(20, int(50 * scale))

    # Leave space on the left to pull the word backwards
    pull_limit = max(15, min(int(140 * scale), int(cur_width * 0.22)))

    # Position the answers vertically on the right
    target_area = max(80, cur_height - int(210 * scale))
    choices = state["choices"]
    target_rects = []

    for i in range(len(choices)):
        fraction = (i + 0.5) / len(choices)
        target_y = int(cur_height // 2 - target_area // 2 + fraction * target_area)

        rect = pg.Rect(0, 0, target_width, target_height)
        rect.center = (int(cur_width * 0.78), target_y)
        target_rects.append(rect)

    # Reset shot position when changing window size
    if state["window_size"] != (cur_width, cur_height):
        state["window_size"] = (cur_width, cur_height)
        state["position"] = anchor.copy()
        state["velocity"] = pg.Vector2(0, 0)
        state["moving"] = False
        state["dragging"] = False

    # Calculate projectile rectangle
    def projectile_rect():
        rect = pg.Rect(0, 0, word_width, word_height)
        rect.center = (int(state["position"].x), int(state["position"].y))
        return rect

    # Calculate the position while dragging
    def dragged_position(mouse):
        pull = pg.Vector2(mouse) - anchor

        # Only allow backwards pulling
        pull.x = min(0, pull.x)

        if pull.length() > pull_limit:
            pull.scale_to_length(pull_limit)

        return anchor + pull

    # Events -----------------------------------------------------------------------------
    for event in events:

        # Return to game select when ESC is pressed
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                return "game_select"

        # Stop input during round feedback
        if state["phase"] != "playing":
            continue

        # Click the main word to start dragging
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if not state["moving"] and projectile_rect().collidepoint(event.pos):
                state["dragging"] = True
                state["position"] = dragged_position(event.pos)

        # Drag the word backwards to aim
        elif event.type == pg.MOUSEMOTION:
            if state["dragging"] and event.buttons[0]:
                state["position"] = dragged_position(event.pos)

        # Release the word to shoot
        elif event.type == pg.MOUSEBUTTONUP and event.button == 1:
            if state["dragging"]:
                state["position"] = dragged_position(event.pos)
                pull = state["position"] - anchor
                state["dragging"] = False

                # Greater pull distance produces greater speed
                if pull.length() >= max(4, int(8 * scale)) and pull.x < 0:
                    state["velocity"] = -pull * 9.0
                    state["moving"] = True
                else:
                    state["position"] = anchor.copy()

    # Move the launched word --------------------------------------------------------------
    if state["phase"] == "playing" and state["moving"]:
        previous_position = state["position"].copy()
        state["position"] += state["velocity"] * min(max(dt, 0), 0.05)

        # Detect the first answer hit along the movement path
        hits = []

        for i, target_rect in enumerate(target_rects):
            expanded = target_rect.inflate(word_width, word_height)
            intersection = expanded.clipline((int(previous_position.x), int(previous_position.y)), (int(state["position"].x), int(state["position"].y)))

            if intersection:
                hit_position = pg.Vector2(intersection[0])
                hits.append(((hit_position - previous_position).length_squared(), i))

        if hits:
            hit_index = min(hits)[1]
            correct = choices[hit_index]["correct"]

            # Stop timer when the words collide
            elapsed = (pg.time.get_ticks() - state["start_time"]) / 1000.0

            state["results"].append({"time": elapsed, "correct": correct})
            state["hit_index"] = hit_index
            state["correct"] = correct
            state["phase"] = "feedback"
            state["feedback_start"] = pg.time.get_ticks()
            state["moving"] = False

            # Stop the projectile at the answer
            state["position"] = pg.Vector2(target_rects[hit_index].center)

        # If the shot misses, reset it without ending the round
        elif (state["position"].x > cur_width + word_width or state["position"].x < -word_width or state["position"].y > cur_height + word_height or state["position"].y < -word_height):
            state["position"] = anchor.copy()
            state["velocity"] = pg.Vector2(0, 0)
            state["moving"] = False

    # Move to next round after a short feedback delay -------------------------------------
    if state["phase"] == "feedback":
        if pg.time.get_ticks() - state["feedback_start"] >= 750:
            state["round_index"] += 1

            if state["round_index"] >= state["rounds"]:
                state["phase"] = "results"
                state["results_scroll"] = 0
                return "slingshot"

            slingshot_new_round(state)
            state["position"] = anchor.copy()
            state["window_size"] = (cur_width, cur_height)

    # Draw instructions and timer ---------------------------------------------------------
    instructions = font.render("Drag the left word backwards and release to shoot", True, "black")
    screen.blit(instructions, instructions.get_rect(midtop=(cur_width // 2, int(35 * scale))))

    # Timer runs until the words collide
    if state["phase"] == "playing":
        elapsed = (pg.time.get_ticks() - state["start_time"]) / 1000.0
    else:
        elapsed = state["results"][-1]["time"]

    timer = font.render(f"Time: {elapsed:.2f} s", True, "black")
    screen.blit(timer, timer.get_rect(midtop=(cur_width // 2, int(75 * scale))))

    # Draw starting point
    pg.draw.circle(screen, (160, 160, 160), (int(anchor.x), int(anchor.y)), max(3, int(5 * scale)))

    # Draw aiming line while dragging ----------------------------------------------------
    if state["dragging"]:
        mouse = pg.mouse.get_pos()
        draw_dotted_line(screen, (90, 90, 90), anchor, mouse, max(5, int(12 * scale)), max(1, int(2 * scale)))

    # Draw the answer words on the right -------------------------------------------------
    for i, choice in enumerate(choices):
        bg_color = (0, 0, 0)

        # Green for correct, red for incorrect
        if state["phase"] == "feedback" and state["hit_index"] == i:
            bg_color = (35, 155, 65) if state["correct"] else (195, 45, 45)

        draw_word_box(screen, target_rects[i], choice["word"], scale, bg_color)

    # Draw main word ----------------------------------------------------------------------
    projectile_color = (0, 0, 0)

    # Main word also turns green or red after collision
    if state["phase"] == "feedback":
        projectile_color = (35, 155, 65) if state["correct"] else (195, 45, 45)

    draw_word_box(screen, projectile_rect(), state["main_word"], scale, projectile_color)

    # Feedback text
    if state["phase"] == "feedback":
        feedback_text = "Correct" if state["correct"] else "Incorrect"
        feedback_color = (25, 135, 55) if state["correct"] else (185, 40, 40)

        feedback = font.render(feedback_text, True, feedback_color)
        screen.blit(feedback, feedback.get_rect(center=(cur_width // 2, cur_height - int(50 * scale))))

    return "slingshot"












# Settings screen ______________________________________________________________________________________________________________________________________________
def settings_screen(screen, scale, events, volume, dragging_volume):

    cur_width, cur_height = screen.get_size()

    # Font
    font = pg.font.SysFont("Arial", max(12, int(26 * scale)))

    # Music volume slider ---------------------------------------------------
    slider_width = max(1, int(260 * scale))   # Width of slider
    slider_height = max(2, int(8 * scale))   # Height of slider
    knob_radius = max(3, int(12 * scale))    # Radius of slider knob

    # Create slider rectangle
    slider_rect = pg.Rect(0, 0, slider_width, slider_height)
    slider_rect.center = (cur_width // 2 + int(20 * scale), cur_height // 2 + int(20 * scale))

    # Expand clickable area to include the knob
    click_area = slider_rect.inflate(knob_radius * 2, knob_radius * 3)

    # Events ----------------------------------------------------------------
    # Return to main menu when ESC is pressed
    for event in events:
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                return "menu", volume, False

        # Detect clicking on the volume slider
        elif event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                if click_area.collidepoint(event.pos):
                    dragging_volume = True
                    volume = max(0.0, min(1.0, (event.pos[0] - slider_rect.left) / slider_rect.width))
                    pg.mixer.music.set_volume(volume)

        # Stop dragging when mouse button is released
        elif event.type == pg.MOUSEBUTTONUP:
            if event.button == 1:
                if dragging_volume:
                    volume = max(0.0, min(1.0, (event.pos[0] - slider_rect.left) / slider_rect.width))
                    pg.mixer.music.set_volume(volume)
                dragging_volume = False

    # Update volume continuously while dragging
    if dragging_volume:
        mouse_x = pg.mouse.get_pos()[0]
        volume = max(0.0, min(1.0, (mouse_x - slider_rect.left) / slider_rect.width))
        pg.mixer.music.set_volume(volume)

    # Draw volume slider ----------------------------------------------------
    label = font.render("Music Volume", True, "black")
    label_rect = label.get_rect(midbottom=(cur_width // 2, slider_rect.top - int(30 * scale)))
    screen.blit(label, label_rect)

    # Draw slider background
    pg.draw.rect(screen, (190, 190, 190), slider_rect, border_radius=max(1, int(4 * scale)))

    # Draw filled section of slider
    filled_rect = slider_rect.copy()
    filled_rect.width = int(slider_width * volume)

    if filled_rect.width > 0:
        pg.draw.rect(screen, (55, 55, 55), filled_rect, border_radius=max(1, int(4 * scale)))

    # Draw slider knob
    knob_x = slider_rect.left + filled_rect.width
    pg.draw.circle(screen, "black", (knob_x, slider_rect.centery), knob_radius)

    # Draw current volume percentage
    percent_font = pg.font.SysFont("Arial", max(12, int(18 * scale)))
    percent_text = percent_font.render(f"{round(volume * 100)}%", True, "black")
    percent_rect = percent_text.get_rect(midleft=(slider_rect.right + int(25 * scale), slider_rect.centery))
    screen.blit(percent_text, percent_rect)

    # Draw volume icon ------------------------------------------------------
    icon_x = slider_rect.left - int(40 * scale)
    icon_y = slider_rect.centery
    icon_size = max(2, int(10 * scale))

    # Speaker shape
    speaker_points = [(icon_x - icon_size, icon_y - icon_size // 2), (icon_x - icon_size // 2, icon_y - icon_size // 2), (icon_x + icon_size // 4, icon_y - icon_size), (icon_x + icon_size // 4, icon_y + icon_size), (icon_x - icon_size // 2, icon_y + icon_size // 2), (icon_x - icon_size, icon_y + icon_size // 2)]

    pg.draw.polygon(screen, "black", speaker_points)

    # Sound wave when volume is above zero
    if volume > 0:
        wave_rect = pg.Rect(icon_x + int(-5 * scale), icon_y - int(13 * scale), max(2, int(24 * scale)), max(2, int(26 * scale)))
        pg.draw.arc(screen, "black", wave_rect, -0.7, 0.7, max(1, int(2 * scale)))

    # Muted icon when volume is zero
    else:
        pg.draw.line(screen, "black", (icon_x - int(5 * scale), icon_y - int(12 * scale)), (icon_x + int(10 * scale), icon_y + int(12 * scale)), max(1, int(2 * scale)))

    return "settings", volume, dragging_volume












# GUI manager/screen set up ______________________________________________________________________________________________________________________________________________
def GUI():
    # Initializes pg & variables
    pg.init()

    running = True

    base_width = 800
    base_height = 600

    selected = None
    game_selected = None          # Tracks selected game button
    current_screen = "menu"
    previous_screen = None
    pending_screen = None         # Screen waiting to be displayed

    deck_data = None              # Stores the current deck editor data
    deck_manager = None           # Stores multiple decks and delete confirmation
    slingshot_state = None        # Stores Slingshot setup, gameplay and results
    catch_state = None            # Stores Catch game setup, gameplay and results

    clock = pg.time.Clock()       # Controls the frame rate

    transition_start = 0          # Time when button was clicked
    transition_delay = 300        # Delay in milliseconds (300 = 0.3 seconds)

    # Music variables
    volume = 1                   # Initial music volume (100%)
    dragging_volume = False      # Whether the user is dragging the slider
    pg.mixer.pre_init(           # Audio was crackling a bit so I had to find a way to fix that
            frequency=44100,
            size=-16,
            channels=2,
            buffer=1024
        )

    

    # Sets up window -----------------------------------------------------------------
    screen = pg.display.set_mode((800, 600), pg.RESIZABLE)     # Starts at 800x600 pixels but canbe resized
    pg.display.set_caption("Menomics Game")                    # Sets the name of the window
    
    # Load logo image ----------------------------------------------------------------
    logo_o = pg.image.load(Path(__file__).parent / "logo.png").convert_alpha()

    # Load background music ----------------------------------------------------------
    music_path = Path(__file__).parent / "Human_music_remix.wav"  # Music file in the game folder
    pg.mixer.music.load(str(music_path))              # Loads the music file
    pg.mixer.music.set_volume(volume)                 # Sets initial music volume
    pg.mixer.music.play(-1)                           # Plays music continuously (-1 = infinite loop)

    # Loop for window to stay open until it is quit ----------------------------------
    while running:

        # Events
        events = pg.event.get()  # Retrieves all pending events once per frame

        for event in events:
            if event.type == pg.QUIT:  # If quit
                running = False

        if not running:
            break
        
        screen.fill((255, 255, 255))                           # Make screen white

        previous_screen = current_screen

        
        # Auto scales button if window size changed
        cur_width, cur_height = screen.get_size()              # Gets window size

        scale_x = cur_width / base_width   
        scale_y = cur_height / base_height

        scale = min(scale_x, scale_y)

        
        # Displays the current screen
        if current_screen == "menu":

            if pending_screen is None:
                next_screen, selected = menu_screen(screen, scale, events, selected, logo_o)

                # If button clicked, start the screen transition delay
                if next_screen != current_screen:
                    pending_screen = next_screen
                    transition_start = pg.time.get_ticks()

            else:
                # Keep drawing the selected button during the delay
                menu_screen(screen, scale, [], selected, logo_o)

                # Change screens once the delay has passed
                if pg.time.get_ticks() - transition_start >= transition_delay:
                    current_screen = pending_screen
                    pending_screen = None

        # Game select screen
        elif current_screen == "game_select":

            if pending_screen is None:
                next_screen, game_selected = game_select_screen(screen, scale, events, game_selected)

                # If button clicked, start the screen transition delay
                if next_screen != current_screen:
                    pending_screen = next_screen
                    transition_start = pg.time.get_ticks()

            else:
                # Keep drawing the selected button during the delay
                game_select_screen(screen, scale, [], game_selected)

                # Change screens once the delay has passed
                if pg.time.get_ticks() - transition_start >= transition_delay:
                    current_screen = pending_screen
                    pending_screen = None

        # Deck management screen
        elif current_screen == "deck_list":

            # Load saved decks when opening deck management
            if deck_manager is None:
                deck_manager = {"decks": load_decks(), "scroll": 0, "confirm": None}

            # Display saved decks with New, Edit and Delete controls
            current_screen, new_editor = deck_list_screen(screen, scale, events, deck_manager)

            if new_editor is not None:
                deck_data = new_editor

            # Reload deck data next time deck management opens
            if current_screen == "game_select":
                deck_manager = None

        # Deck editor screen
        elif current_screen == "deck":

            # Display deck editor and process its events
            current_screen = deck_screen(screen, scale, events, deck_data, deck_manager["decks"])

            # Reset editor data after leaving
            if current_screen != "deck":
                deck_data = None

        # Catch the falling words game screen
        elif current_screen == "catch_words":

            # Initialize Catch game settings when entering
            if catch_state is None:
                catch_state = new_catch_state()

            # Calculate time passed since the previous frame
            delta_time = clock.get_time() / 1000.0

            # Display setup, game or results
            current_screen = catch_words_screen(screen, scale, events, catch_state, delta_time)

            # Reset game when leaving Catch
            if current_screen != "catch_words":
                catch_state = None

        # Slingshot game screen
        elif current_screen == "slingshot":

            # Initialize Slingshot settings when entering the game
            if slingshot_state is None:
                slingshot_state = new_slingshot_state()

            # Calculate time passed since the previous frame
            delta_time = clock.get_time() / 1000.0

            # Display setup, game or results
            current_screen = slingshot_screen(screen, scale, events, slingshot_state, delta_time)

            # Reset game when leaving Slingshot
            if current_screen != "slingshot":
                slingshot_state = None

        # Settings screen
        elif current_screen == "settings":
            current_screen, volume, dragging_volume = settings_screen(screen, scale, events, volume, dragging_volume)

        # Resets button selection when returning to the main menu
        if previous_screen != "menu" and current_screen == "menu":
            selected = None

        # Resets game selection when entering game select
        if previous_screen != "game_select" and current_screen == "game_select":
            game_selected = None

        pg.display.flip()                                     # Updates display
        clock.tick(60)                                        # 60 FPS
    pg.quit()                                                 # Quits pygame

    

# Run
GUI()