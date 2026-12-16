import gradio as gr

from src.auth.honeyword_authentication import (
    initialize_system,
    register_honeyword_user,
    login_honeyword_user
)


def register_user(username, password, candidate_count):
    if not username or not password:
        return "Please enter both username and password."

    try:
        success = register_honeyword_user(
            username.strip(),
            password,
            int(candidate_count)
        )

        if success:
            return (
                "Registration successful! "
                "Your account and honeywords have been created."
            )

        return "Username already exists. Please choose another."

    except Exception:
        return (
            "Registration could not be completed. "
            "Please check that the Honeychecker service is running."
        )


def login_user(username, password):
    if not username or not password:
        return "Please enter both username and password."

    try:
        result = login_honeyword_user(
            username.strip(),
            password
        )

        messages = {
            "AUTHENTICATED": "Authentication successful! Welcome.",
            "HONEYWORD_DETECTED": (
                "SECURITY ALERT: A honeyword was entered. "
                "A possible unauthorized access attempt was detected."
            ),
            "INVALID_CREDENTIALS": "Invalid username or password.",
            "HONEY_CHECKER_UNAVAILABLE": (
                "Honeychecker service is unavailable. Please try again."
            ),
            "SYSTEM_ERROR": "An authentication system error occurred."
        }

        return messages.get(result, "Unexpected authentication result.")

    except Exception:
        return "Unable to complete login. Please try again."


with gr.Blocks(title="Decoy Authentication System") as demo:

    gr.Markdown(
        """
        # 🔐 Decoy Authentication System

        ### Honeyword-Based Authentication and Intrusion Detection

        An MSc research project demonstrating how honeywords
        can detect unauthorized access following credential database theft.
        """
    )

    with gr.Tabs():

        with gr.Tab("Home"):
            gr.Markdown(
                """
                ## Welcome

                This system uses honeywords (decoy passwords)
                alongside a genuine password to detect suspicious
                authentication attempts.

                **Main features:**
                - Secure user registration
                - Honeyword generation
                - Genuine password verification
                - Separate Honeychecker service
                - Unauthorized access detection
                """
            )

        with gr.Tab("Register"):
            gr.Markdown("## Create an Account")

            reg_username = gr.Textbox(
                label="Username",
                placeholder="Enter a username"
            )

            reg_password = gr.Textbox(
                label="Password",
                type="password",
                placeholder="Enter a strong password"
            )

            candidate_count = gr.Slider(
                minimum=3,
                maximum=10,
                value=5,
                step=1,
                label="Number of password candidates"
            )

            register_button = gr.Button(
                "Register",
                variant="primary"
            )

            registration_result = gr.Markdown()

            register_button.click(
                fn=register_user,
                inputs=[
                    reg_username,
                    reg_password,
                    candidate_count
                ],
                outputs=registration_result
            )

        with gr.Tab("Login"):
            gr.Markdown("## User Authentication")

            login_username = gr.Textbox(
                label="Username",
                placeholder="Enter your username"
            )

            login_password = gr.Textbox(
                label="Password",
                type="password",
                placeholder="Enter your password"
            )

            login_button = gr.Button(
                "Login",
                variant="primary"
            )

            login_result = gr.Markdown()

            login_button.click(
                fn=login_user,
                inputs=[
                    login_username,
                    login_password
                ],
                outputs=login_result
            )

        with gr.Tab("About"):
            gr.Markdown(
                """
                ## About the Research

                **Project:** Decoy Authentication System

                **Technologies:**
                - Python
                - Gradio
                - FastAPI
                - SQLite
                - Argon2id
                - Honeyword-based authentication

                **Purpose:**

                To evaluate the effectiveness of honeywords
                in detecting unauthorized access attempts.
                """
            )

    gr.Markdown(
        "---\n"
        "MSc Research Project | Decoy Authentication System"
    )


if __name__ == "__main__":
    initialize_system()
    demo.launch()
