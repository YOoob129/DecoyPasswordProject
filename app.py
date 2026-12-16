from src.interface.gradio_app import demo, initialize_system

initialize_system()

demo.launch(server_name="0.0.0.0", server_port=7860)
