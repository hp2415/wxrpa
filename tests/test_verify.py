import uiautomation as auto
import time
import win32clipboard
from loguru import logger

def get_clipboard_text():
    win32clipboard.OpenClipboard()
    try:
        data = win32clipboard.GetClipboardData(win32clipboard.CF_UNICODETEXT)
    except:
        data = ""
    finally:
        win32clipboard.CloseClipboard()
    return data

def set_clipboard_text(text):
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_UNICODETEXT, text)
    win32clipboard.CloseClipboard()

def test_verify_rpa():
    logger.info("验证机制测试：尝试读取输入框内容...")
    
    # 假设微信窗口已经打开
    wx_window = auto.WindowControl(searchDepth=1, Name="微信")
    if not wx_window.Exists(0):
        # 宽泛查找
        for cls in ["Qt51514QWindowIcon", "mmui::MainWindow"]:
            wx_window = auto.WindowControl(searchDepth=1, ClassName=cls)
            if wx_window.Exists(0): break
            
    if not wx_window.Exists(0):
        logger.error("未找到微信窗口")
        return

    wx_window.SetActive()
    time.sleep(1)
    
    # 模拟在输入框中留点东西
    logger.info("检查输入框是否残留内容...")
    
    # 清空剪贴板标记
    set_clipboard_text("EMPTY_MARKER")
    
    # 尝试全选并复制
    auto.SendKeys('{CTRL}a', waitTime=0.2)
    auto.SendKeys('{CTRL}c', waitTime=0.3)
    
    content = get_clipboard_text()
    if content == "EMPTY_MARKER" or content == "":
        logger.success("输入框当前为空（或无法读取）。")
    else:
        logger.warning(f"检测到输入框残留内容: {content}")

if __name__ == "__main__":
    test_verify_rpa()
