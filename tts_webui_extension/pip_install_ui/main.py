import gradio as gr
from tts_webui.utils.pip_install import pip_install_wrapper, pip_uninstall_wrapper


def pip_install_ui_ui():
    gr.Markdown(
        """
    # 🔧 Pip Install UI
    
    ### ⚠️ SECURITY WARNING ⚠️
    
    **This extension allows running pip install/uninstall commands from the web interface.**
    
    **CRITICAL SECURITY RISKS:**
    - Anyone with access to this UI can install arbitrary Python packages
    - Malicious packages could compromise your system
    - Packages can execute code during installation
    - Your system could be exposed to supply chain attacks
    
    **RECOMMENDATIONS:**
    - **DISABLE this extension when not actively using it**
    - Only use on localhost, NEVER expose to public internet
    - Only install packages from trusted sources
    - Review package names carefully before installing
    - Keep this tab closed when sharing your screen
    - Consider using a virtual environment or container
    
    **To disable this extension:** Go to the Extensions tab and click "Disable" for this extension.
    
    ---
    """
    )
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### Install Package")
            package_input = gr.Textbox(
                label="Package Name(s)",
                placeholder="e.g., numpy pandas or numpy==1.24.0",
                info="Enter package name(s) with optional version specifiers",
            )
            install_button = gr.Button("Install Package", variant="primary")
            
        with gr.Column():
            gr.Markdown("### Uninstall Package")
            uninstall_input = gr.Textbox(
                label="Package Name",
                placeholder="e.g., numpy",
                info="Enter the exact package name to uninstall",
            )
            uninstall_button = gr.Button("Uninstall Package", variant="stop")
    
    with gr.Accordion("Installation/Uninstallation Console", open=True):
        console_output = gr.HTML()
    
    gr.Markdown(
        """
    ---
    ### Usage Examples:
    - Install single package: `numpy`
    - Install specific version: `numpy==1.24.0`
    - Install multiple packages: `numpy pandas matplotlib`
    - Install with extras: `package[extra]`
    - Install from git: `git+https://github.com/user/repo.git`
    
    ### After Installation:
    **You must restart the webui** for newly installed packages to be available.
    """
    )
    
    def install_package(package_name):
        if not package_name or not package_name.strip():
            yield "Error: Please enter a package name"
            return
        
        package_name = package_name.strip()
        yield f"Installing: {package_name}...<br />"
        yield from pip_install_wrapper(package_name, package_name, include_gradio=False)()
    
    def uninstall_package(package_name):
        if not package_name or not package_name.strip():
            yield "Error: Please enter a package name"
            return
        
        package_name = package_name.strip()
        yield f"Uninstalling: {package_name}...<br />"
        yield from pip_uninstall_wrapper(package_name, package_name)()
    
    install_button.click(
        fn=install_package,
        inputs=[package_input],
        outputs=[console_output],
        api_name="pip_install_ui_install",
    )
    
    uninstall_button.click(
        fn=uninstall_package,
        inputs=[uninstall_input],
        outputs=[console_output],
        api_name="pip_install_ui_uninstall",
    )


def extension__tts_generation_webui():
    pip_install_ui_ui()
    
    return {
        "package_name": "tts_webui_extension.pip_install_ui",
        "name": "Pip Install UI",
        "requirements": "git+https://github.com/rsxdalv/tts_webui_extension.pip_install_ui@main",
        "description": "Install and uninstall Python packages from the web UI. Disable when not in use for security.",
        "extension_type": "interface",
        "extension_class": "tools",
        "author": "Your Name",
        "extension_author": "rsxdalv",
        "license": "MIT",
        "website": "https://github.com/rsxdalv/tts_webui_extension.pip_install_ui",
        "extension_website": "https://github.com/rsxdalv/tts_webui_extension.pip_install_ui",
        "extension_platform_version": "0.0.1",
    }


if __name__ == "__main__":
    if "demo" in locals():
        locals()["demo"].close()
    with gr.Blocks() as demo:
        with gr.Tab("Pip install ui", id="pip_install_ui"):
            pip_install_ui_ui()

    demo.launch(
        server_port=7772,  # Change this port if needed
    )
