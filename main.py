from dataclasses import dataclass, field
from drafter import *
import secrets
from datetime import datetime


# Website Settings
set_website_title("Unlocked")
set_website_style("pico")

set_site_information(
    author="Ryan Simpkins",
    description="Encrypt and Decrypt messages using random keys.",
    sources="",
    planning=[],
    links=["https://github.com/ryansim-cloud/Unlocked_3"]
)

hide_debug_information()
set_website_framed(False)


# Encryption Records
@dataclass
class EncryptionRecord:
    original_message: str
    encrypted_message: str
    encryption_key: str
    date_created: str


# State
@dataclass
class State:
    current_message: str = ""
    current_key: str = ""
    current_encrypted: str = ""
    current_decrypted: str = ""
    error_message: str = ""
    history: list[EncryptionRecord] = field(default_factory=list)


# Home Page
@route
def index(state: State) -> Page:
    return Page(
        state,
        [
            Header("Unlocked!"),
            Text("Your simple message encryption tool."),
            Text("Encrypt messages, generate keys, and decrypt messages."),
            HorizontalRule(),
            Header("Get Started"),
            Button("Encrypt a Message", "open_encrypt_page"),
            Button("Decrypt a Message", "open_decrypt_page"),
            Button("View Encryption History", "history_page"),
            Button("Help", "help_page")
        ]
    )


# Open Encryption Page
# Reset old inputs so they do not appear when entering the page.
@route
def open_encrypt_page(state: State) -> Page:
    state.current_message = ""
    state.current_key = ""
    state.current_encrypted = ""
    state.current_decrypted = ""
    state.error_message = ""

    return encrypt_page(state)


# Encryption Page
@route
def encrypt_page(state: State) -> Page:
    return Page(
        state,
        [
            Header("Encrypt a Message"),
            Text("Enter the message you want to encrypt:"),

            Row(
                TextBox(
                    "message",
                    state.current_message,
                    autocomplete="off",
                    placeholder="Type your message here..."
                ),
                Button("Clear", "clear_encrypt_message")
            ),

            Row(
                Button("Generate Key", "generate_key"),
                Button("Encrypt Message", "encrypt_message")
            ),

            HorizontalRule(),

            Header("Your Encryption Key"),
            Text(state.current_key),

            Header("Encrypted Result"),
            Text(state.current_encrypted),

            Text(state.error_message),

            HorizontalRule(),
            Button("Back to Home", "index")
        ]
    )


# Clear Encryption Message
@route
def clear_encrypt_message(state: State, message: str) -> Page:
    state.current_message = ""
    state.current_encrypted = ""
    state.error_message = ""

    return encrypt_page(state)


# Decryption Page
@route
def decrypt_page(state: State) -> Page:
    return Page(
        state,
        [
            Header("Decrypt a Message"),
            Text("Enter the encrypted message and its key:"),

            Header("Encrypted Message"),
            Row(
                TextBox(
                    "encrypted_message",
                    state.current_encrypted,
                    autocomplete="off",
                    placeholder="Paste your encrypted message..."
                ),
                Button("Clear", "clear_decrypt_message")
            ),

            Header("Encryption Key"),
            Row(
                TextBox(
                    "entered_key",
                    state.current_key,
                    autocomplete="off",
                    placeholder="Enter your key..."
                ),
                Button("Clear", "clear_decrypt_key")
            ),

            Button("Decrypt Message", "decrypt_message"),

            HorizontalRule(),

            Header("Original Message"),
            Text(state.current_decrypted),

            Text(state.error_message),

            HorizontalRule(),
            Button("Back to Home", "index")
        ]
    )


# Open Decryption Page
# Reset old inputs so they do not appear when entering the page.
@route
def open_decrypt_page(state: State) -> Page:
    state.current_encrypted = ""
    state.current_key = ""
    state.current_decrypted = ""
    state.error_message = ""

    return decrypt_page(state)


# Clear Encrypted Message
@route
def clear_decrypt_message(
    state: State,
    encrypted_message: str,
    entered_key: str
) -> Page:

    state.current_encrypted = ""
    state.current_key = entered_key
    state.current_decrypted = ""
    state.error_message = ""

    return decrypt_page(state)


# Clear Encryption Key
@route
def clear_decrypt_key(
    state: State,
    encrypted_message: str,
    entered_key: str
) -> Page:

    state.current_encrypted = encrypted_message
    state.current_key = ""
    state.current_decrypted = ""
    state.error_message = ""

    return decrypt_page(state)


# History Page
@route
def history_page(state: State) -> Page:
    history_display = []

    if len(state.history) == 0:
        history_display.append(
            Text("You do not have any previous encryption records.")
        )

    else:
        for record in state.history:
            history_display.append(
                Header("Encryption Record")
            )

            history_display.append(
                Text("Original Message: " + record.original_message)
            )

            history_display.append(
                Text("Encrypted Message: " + record.encrypted_message)
            )

            history_display.append(
                Text("Encryption Key: " + record.encryption_key)
            )

            history_display.append(
                Text("Date Created: " + record.date_created)
            )

            history_display.append(HorizontalRule())

    return Page(
        state,
        [
            Header("Encryption History"),
            Text("Your previously encrypted messages appear below."),
            *history_display,
            Button("Back to Home", "index")
        ]
    )


# Help Page
@route
def help_page(state: State) -> Page:
    return Page(
        state,
        [
            Header("How to Use Unlocked!"),

            Header("Step 1: Encrypt"),
            Text("Open the Encrypt page and enter your message."),

            Header("Step 2: Generate a Key"),
            Text("Click Generate Key to create a random encryption key."),

            Header("Step 3: Encrypt Your Message"),
            Text("Click Encrypt Message to create your encrypted message."),

            Header("Step 4: Save Your Key"),
            Text("Keep your encryption key somewhere safe. You need it to decrypt your message."),

            Header("Step 5: Decrypt"),
            Text("Open the Decrypt page and enter your encrypted message and key."),

            Header("Step 6: Recover Your Message"),
            Text("Click Decrypt Message to recover your original message."),

            HorizontalRule(),
            Button("Back to Home", "index")
        ]
    )


# Generate a Random Key
def generate_random_key() -> str:
    return str(secrets.randbelow(25) + 1)


# Generate Key Route
@route
def generate_key(state: State, message: str) -> Page:
    state.current_message = message
    state.current_key = generate_random_key()
    state.current_encrypted = ""
    state.error_message = ""

    return encrypt_page(state)


# Encrypting Text Helper Function
def encrypt_text(message: str, key: str) -> str:
    shift = int(key)
    encrypted = ""

    for character in message:
        if character.isalpha():
            if character.isupper():
                base = ord("A")
            else:
                base = ord("a")

            new_character = chr(
                (ord(character) - base + shift) % 26 + base
            )

            encrypted += new_character

        else:
            encrypted += character

    return encrypted


# Encrypt Message Route
@route
def encrypt_message(state: State, message: str) -> Page:
    state.current_message = message

    if state.current_message == "":
        state.error_message = "ERROR: Please enter a message."

    elif state.current_key == "":
        state.error_message = "ERROR: Please generate a key first."

    else:
        state.current_encrypted = encrypt_text(
            state.current_message,
            state.current_key
        )

        state.error_message = ""

        record = EncryptionRecord(
            state.current_message,
            state.current_encrypted,
            state.current_key,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )

        state.history.append(record)

    return encrypt_page(state)


# Decrypting Text Helper Function
def decrypt_text(message: str, key: str) -> str:
    reverse_key = 26 - int(key)

    return encrypt_text(message, str(reverse_key))


# Decrypt Message Route
@route
def decrypt_message(
    state: State,
    encrypted_message: str,
    entered_key: str
) -> Page:

    state.current_encrypted = encrypted_message
    state.current_key = entered_key

    if encrypted_message == "" or entered_key == "":
        state.error_message = "ERROR: Please enter a message and a key."
        state.current_decrypted = ""

    else:
        try:
            state.current_decrypted = decrypt_text(
                encrypted_message,
                entered_key
            )

            state.error_message = ""

        except ValueError:
            state.current_decrypted = ""
            state.error_message = "ERROR: Your key must be a number."

    return decrypt_page(state)


# Test Initial Page
assert_state(index(State()), State())


# Launch Website
start_server(State())
