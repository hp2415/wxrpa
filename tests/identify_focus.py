import uiautomation as auto
import time
from loguru import logger

def identify():
    logger.info("请在 3 秒主点击微信的聊天输入框，并确保光标在闪烁...")
    time.sleep(3)
    
    focused_control = auto.GetFocusedControl()
    if not focused_control:
        logger.error("未能抓取到焦点控件，请重试。")
        return

    logger.success("成功抓取到焦点控件！")
    print("-" * 30)
    print(f"类型 (Type): {focused_control.ControlTypeName}")
    print(f"名称 (Name): '{focused_control.Name}'")
    print(f"ID (AutoId): '{focused_control.AutomationId}'")
    print(f"类名 (Class): {focused_control.ClassName}")
    
    # 溯源父级，看看它属于哪个容器
    parent = focused_control.GetParentControl()
    if parent:
        print(f"父级 ID: '{parent.AutomationId}' | 父级类名: {parent.ClassName}")
    
    rect = focused_control.BoundingRectangle
    print(f"相对于屏幕的坐标: {rect}")
    print("-" * 30)

if __name__ == "__main__":
    identify()
