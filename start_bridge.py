from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import subprocess


def main():
    address = ("127.0.0.1", 52934)
    site = Path(__file__).resolve().with_name("web")
    handler = partial(SimpleHTTPRequestHandler, directory=str(site))
    app_data = Path(os.environ["LOCALAPPDATA"])
    browsers = [app_data / name / "Application" / "chrome.exe" for name in ("BrowserOS", "BrowserClaw")]
    with ThreadingHTTPServer(address, handler) as server:
        url = f"http://{address[0]}:{address[1]}/"
        print(
            "桥接网页已启动。游戏期间请保持本窗口开启。\n"
            "如果关掉了浏览器或桥接标签页，只要本窗口还开着，"
            "就可以在浏览器地址栏输入下面的网址重新打开桥接页。\n"
            f"{url}",
            flush=True,
        )
        browser = next((path for path in browsers if path.is_file()), None)
        if browser:
            subprocess.Popen([str(browser), url])
        else:
            os.startfile(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
