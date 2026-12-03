import os
import sys
import webview


def get_resource_path(filename: str) -> str:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, filename)


def main() -> None:
    html_path = get_resource_path("starvanguard3d.html")
    webview.create_window(
        title="StarVanguard 3D",
        url=f"file://{html_path}",
        width=1280,
        height=800,
        resizable=True,
    )
    webview.start()


if __name__ == "__main__":
    main()